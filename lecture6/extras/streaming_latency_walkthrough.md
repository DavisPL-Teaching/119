# Walkthrough for 12/2 Poll

(On streaming pipeline latency)

a)

- This is a streaming pipeline, so one item comes in at a time.
- Takes 1 ms to do map, 1 ms to do filter, and we have to do these in order, so 2 ms total

b)
Would your answer change if the pipeline was based on microbatch sizes of 5 ms?

- we wait for 5ms for the microbatch -- on average, we wait 2.5ms per item
- we do 1ms for map
- we do 1ms for filer
- total latency
    = average of (end_time_item_X - start_time_item_X)
    = (2.5ms) + 1ms + 1ms = 4.5ms.

4.5 ms > 2ms, so we will wait longer on average (latency will increase).

This is always the case - microbatch trades latency for throughput.
(Higher latency, but we get higher throughput in return.)
