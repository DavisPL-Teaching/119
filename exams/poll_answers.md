# In-class poll answers

You can use the in-class polls to help study for the exams.

Sep 23:
Tools required and characteristics and needs of your application will change drastically with the size of the dataset.

Sep 25:
N/A

Sep 28:
1) One possible answer: input file does not exist
    Another answer: extract() crashes with a runtime error or syntax error
2) No, because the maximum row of a dataset is not always unique.

Sep 30:
All except B ("Will speed up the development of a one-off script")

Oct 2:
1) Edges from:
read -> max, min, and avg
max, min, and avg -> print
max, min, and avg -> save

2) read -> print or read -> save (give a specific example)

Oct 5:
T, F, F
Note: we saw an example of the first one in class.
For an example you could either consider two different ways to divide
the pipeline into "tasks" or "nodes", or you could do something like
(add columns x and y to get x + y) -> (add new column to z to get x + y + z)
and
(add columns x and z to get x + z) -> (add new column to y to get x + y + z)

Oct 7:
Throughput = 1,000 records/hr (or 16.7 records/minute or 24,000 records/day)

Avg latency = 30 minutes
The medical records are uniformly distributed and take between 0 and 60 minutes
to process, so on average they take 30 minutes to process.

Oct 12:
1) A, C, D, G
2) F, F, F, T, T, F

Oct 14:
A, B, C, D, E, G.
(All options except: To load & use pandas to calculate the max and average of a DataFrame)

Oct 16:
1. B, C, D
2. B, C, D, E, F (all except A)

Oct 19:
Options #1-5, #7, and the last 2
ls, ls -alh, echo $PATH, python3 --version, conda list, git status, cat, less

Oct 21:
1) Some possible answers: `cd folder/`, `cp file1.txt file2.txt`
2) Some possible answers: `ls -alh`, `python3 --version`
3) Correct answers: C, D, E, F

Oct 23:
B, E, and F.

Oct 26:
1, 2: no one correct answer, most answers will likely be clustered around 8 GB or 16GB
3: Pandas requires 5-10x the amount of RAM as your dataset, so for 16GB you should have gotten 1.6GB to 3.2GB for the lagest dataset you can handle.

Oct 28:
1. Parallel
2. Parallel + Concurrent
3. Parallel + Concurrent
4. Concurrent + Distributed
5. Parallel + Distributed
6. Parallel + Concurrent + Distributed

Oct 30:
1. Any value between 2 and 200 (inclusive).
If you said between 0 and 200 that is also close (would be worth a point).

2. AB D FGH
Concurrency, Parallelism, Contention, Race Condition, Data Race -
and Spooky Halloween Vibes, because data races are scary!! :-)

Nov 2:
Data parallelism at tasks 1, 2, and 3
No task parallelism
Pipeline parallelism between nodes (1, 2) or (2, 3).
NOTE: Pipeline parallelism will not appear on the midterm.

Nov 4:
1. Data parallelism: **single node**
Task parallelism: **between a pair of nodes**
Pipeline parallelism: **between a pair of nodes**
NOTE: Pipeline parallelism will not appear on the midterm.

Nov 9:
T = 300 ms
S = 3 ms
Speedup <= T / S = 100x.
Maximum speedup is 100x
(same as the # of data items - this is not a coincidence)
(note: no units.)

Nov 13:
C and E: CPU cores & RAM available

Nov 16:
5, 6, and 8
Note that, depending on assumptions about how regular the timestamps are or if the input data is sorted by row #, it may be possible to make these data-parallel also.
But it is definitely not very straightforward compared to the others.

Nov 18:
1: Lazy, 2: Lazy, 3: Not Lazy
Bonus: 5ms + 5ms + 5ms = 15 ms.

Nov 20:
Multiple solutions are possible
Map stage should describe a map on each input row (T1) to an output row (T2)
Reduce stage should describe how to combine two output rows (two T2s, get a single T2)
Example solution:
Map stage: map each row to (city name, avg_temp / population)
Reduce stage: for (city1, ratio1), (city2, ratio2), return (city3, ratio3) where ratio3 = max(ratio1, ratio2) and city3 is the corresponding city.

Nov 23:
Narrow: 1, 4, 5, 7
Wide: 2, 3, 6

Nov 25:
C and I only: "They are not optimized for latency" and "Reduce functions may be applied out-of-order"

Nov 30:
B (serving LLM), D (high frequency trading), E (login), F (order qty)

Dec 2:
1. 2ms
3. Yes, the latency would be higher (specifically, around 4.5ms on average).

Dec 4:
1. Event Time
2. Logical Time
3. System Time
4. Real Time
5. Event Time
6. Logical Time + System Time
7. Logical Time + System Time
8. Real Time + Logical Time
9. Event Time
10. Event Time + Logical Time
