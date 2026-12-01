"""
Lecture 6: Streaming Pipelines

Part 1: Introduction:
Batching vs. Streaming

=== Poll ===

Which of the following are disadvantages with MapReduce and RDDs in Spark?
(Select all that apply)

<Options cut>

https://forms.gle/Ewwn1KiXUDrNcziM8

.
.
.

=== Outline ===

A few take-away points from what we will discuss
in the rest of this lecture:

1. Latency matters (for some applications)

2. Time is complicated

Terminology:

- Latency - generalized to pipelines with more than one item
  (Part 1)

- Batch vs. Streaming
  (Part 2)

- Different types of time:
  Real-time, event time, system time, processing time
  (Part 3)

=== Latency in Spark ===

Let's start with an example to illustrate the problem with latency in Spark.

Imagine we are running our own shopping website like Amazon.com. Orders are coming in through
the website to our backend data pipeline and they will be used to process orders and
update our database of how many items we have in our inventory
(as well as other metadata associated with those items).

Let's start with our boilerplate code as always:
"""

import pyspark
from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("OrderProcessing").getOrCreate()
sc = spark.sparkContext

import time

"""
Here's a toy example dataset which conveys the main idea:
"""

# ***** everything comes in here *****
# Uncomment to measure latency
start_time = time.time()

orders = [
    {"order_number": 1, "item": "Apple", "timestamp": "2026-11-25 10:00:00", "qty": 2},
    {"order_number": 2, "item": "Banana", "timestamp": "2026-11-25 10:01:00", "qty": 3},
    {"order_number": 3, "item": "Orange", "timestamp": "2026-11-25 10:02:00", "qty": 1},
    {"order_number": 4, "item": "Apple", "timestamp": "2026-11-25 10:03:00", "qty": 2},
    {"order_number": 5, "item": "Banana", "timestamp": "2026-11-25 10:04:00", "qty": 1},
    {"order_number": 6, "item": "Orange", "timestamp": "2026-11-25 10:05:00", "qty": 1},
]

"""
Let's look at the latency of an example pipeline in Spark:
"""

def process_orders_batch(orders):
    # Load orders as a Spark RDD
    # We need to simulate a smaller number of partitions
    # (we will see why later).
    orders_rdd = sc.parallelize(orders, 2)

    # (You could also do this with a DataFrame, using:
    #  orders_df = spark.createDataFrame(orders)
    #  and to set partitions to 2, orders_df.repartition(2)
    #  we'll stick to RDDs because flatMap is easier on RDDs.)

    # For each order, to simulate processing, let's sleep for a second,
    # then put one order in the output per input quantity.

    # orders_rdd.foreach(lambda x: print("START TIME:", time.time()))

    def expand_order(order):
        return [(order["order_number"], order["item"])] * order["qty"]

    def process_order(order):
        time.sleep(1) # sleep for one second
        return order

    # What flatMap does is replaces each row with a list of rows
    output = orders_rdd.flatMap(expand_order).map(process_order)

    # Ignore this for now
    output.foreach(lambda x: print(f"Processing order... {x}"))
    # Be able to complete processing of each order here.

    # output.foreach(lambda x: print("END TIME:", time.time()))

    # Return the result
    result = output.collect()
    print("Done processing orders")
    return result

# Uncomment to run
result = process_orders_batch(orders)
print(result)
# ***** everything is finished here *****

# Uncomment to measure latency
end_time = time.time()
print(f"Latency for item X = {end_time - start_time}")

"""
Everything works so far!

However, note that no orders actually get processed until
we call the .collect() at the end

(Actually, they get processed when we call .foreach)

Let's uncomment the code to measure the start and end of the pipeline above
("Uncomment to measure time") above.
What happens?

Latency: (FILL IN)

      7.2 seconds

(!) The latency of any individual item is the same as the latency of the whole pipeline!

This is called the "batch processing" model.
MapReduce and Spark are both batch processors.

Orders are grouped into "batches" and processed all as one group.

This means that any orders that come into our server
will have to wait for the batch of orders to complete
before seeing any results.

Customers of our app will experience increased latency as a result.

===== Revisiting: definition of latency =====

How to define latency?

On Homework 1 and earlier in the course,
we limited the input dataset to just one item.
In our case, we have 6 orders, so we would limit the input dataset to just 1 order.

Then we would use the formula:
    latency = (end_time - start_time)

(as above)

This is a simplified model!
It's like saying, to measure how long it takes for an order in a restaurant,
let's just limit the number of customers allowed in the restaurant to 1,
and see how long it takes to complete their order.

Problems with this?

    - If your restaurant is busy, it might be harder to process orders on time.
      We might want to know how long it takes to process orders during a
      busy time, not just when there's nothing else going on.

      (In other words, multiple orders could interfere with each other - resulting in things
       slowing down)

    - Not every order would take the same length! Some orders might take
      longer than others.

Main point: In general, just looking at an input dataset of 1 item is not sufficient.

Exercise:
Can we modify our pipeline above to give some sense of the latency each item is processed?

Let's try to apply our formula to the shopping application.
We have to pick an item X to measure latency for.

(Basically we have to consider where to insert:
start_time = time.time()
complete_time = time.time())
"""

# (Try modifying above, uncommenting, then re-run)

"""
Problem?

There's no way to truly track this for individual items,
because Spark operators are "lazy" at only run on the whole
dataset at `.collect()` time.

Conclusion:
This pipeline is not set up in such a way to measure the progress of
individual items.
I have to collect all orders, put them through the system,
and collect all outputs, before I can see the results.

=== From batch to streaming ===

How can we do better?

Uncomment the output.foreach line above that we ignored.

We get to see the results come out as items are processed!

We want to **actually process them** at this point, instead of waiting for the
whole thing to finish.

That's what we're trying to do going forward, and the Spark Streaming
API will make this easier.

Sneak peak: 2-microbatching.py has an example of a Spark Streaming pipeline.

- orders come in in real time

- orders are processed and the results are collected in real time -- we don't
  have to wait for the entire pipeline to finish processing.
"""

"""
===== General formula for latency =====

Let's generalize latency to a pipeline with more than one item

The fully general formula is:

    latency for item X
        latency_X = (end_time_X - start_time_X)

        start_time_X = when input item X enters the pipeline

        end_time_X = when ALL actions associated with input item X are completed

    avg latency =
             (sum over all items X) latency_X
            ----------------------------------
                 number of items

    Note: Some people look at other metrics besides just average, a common one
          is 99th percentile latency

What does latency mean for our real-world example?

    - latency_X ==> it's the time taken to process some user's order.
    (Like an amazon.com user)
    the actual thing the user cares about.

This is all great!
But it doesn't quite work for plain Spark, for the reasons discussed above.
So we will see a "true streaming" example in Part 2.

=== Recap ===

(We went over a brief overview of some of the above -- we may revisit a couple of things from the above discussion next time)

Today:

- We saw that Spark has a second scalable collection type: DataFrames

  (nicer to work with, prints out like a table)

- We saw the main limitation of Spark: Spark = batch processing, only optimizes for
  throughput, doesn't optimize for latency

- We will introduce streaming frameworks (or real-time processing), such as Spark Streaming
  to handle latency-critical applications

- We saw briefly a little bit about how we will need to generalize the definition of latency
  to correctly account for individual item latency and average latency in such applications.

.
.
.
.
.
(Nov 30)

Finishing some loose ends:

Last time, we discussed how some applications can benefit from low latency; we will use
Apache Spark Streaming (a different API) for this purpose.

- Latency-critical, real-time, or streaming applications are those for which we are looking for low latency (typically, sub-second or even millisecond response times).

We motivated how we need to generalize the def. of latency to account for this.
Rather than using a pipeline of a single item, we have a separate latency **per** item
that we want to measure separately.
(Try: uncommenting output.foreach(lambda x: print(f"Processing order... {x}")) above)

=== Important definitions & Key Facts ===

Definitions:

- Batch processing: a paradigm where all data is loaded in to a pipeline, processed,
  and output is generated in "one big batch"

  + All of the pipelines we've seen up to this point have been batch processing
    (Pandas, PySpark, MapReduce, etc.)

  + For a batch processing pipeline, that means the latency of every individual
    item is equal to the running time of the entire pipeline.

      latency_X = (end_time_X - start_time_X) = T

      where T = running time of the pipeline

  + Every individual order does not see its results completed until the entire
    pipeline is completed (customers are unhappy)

- Streaming pipeline

  (think of "streaming" like the data is streaming or flowing in to your application
   in real time - this is similar to video streaming / audio streaming / etc.)

  + In a streaming pipeline, data is taken in and taken out as the pipeline is
    running, we don't need to finish processing all data before producing the output

  + In a streaming pipeline, the latency of the individual items can differ

      latency_X = (end_time_X - start_time_X)

    will differ between different items X

    We can define the average latency to be the average of the latency for individual
    items. E.g. for 5 items:

      (latency_1 + latency_2 + latency_3 + ... + latency_5) / 5

  + Every individual order is going to see its results sooner, rather than later
    (so individual customers are happy)

  + Latency of individual items will be less than the running time of the entire
    pipeline

      latency_X < T

Sneak peak: So far we're measuring end_time and start_time using time.time();
we haven't talked about how time.time() works or how we are actually measuring
time (this will come up in part 3).
"""
