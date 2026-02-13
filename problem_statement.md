**Ring Station Shards**

Time Limit: **1 seconds**

Memory Limit: **32 MB**

A space station has $n$ docking bays arranged in a ring, numbered $1$ to $n$ clockwise (bay $n$ is followed by bay $1$).

For each bay $i$:

- When you are at bay $i$, you may buy **exactly one** data shard (the bay has unlimited stock). It costs $p_i$ credits.
- To travel clockwise from bay $i$ to the next bay, you must pay an airlock fee $f_i$ credits.

An explorer starts at bay $1$ with $T$ credits and repeatedly performs the following actions at the current bay $i$:

1. If they have at least $p_i$ credits, they buy **one** shard and spend $p_i$ credits; otherwise they buy nothing.
2. If they have at least $f_i$ credits, they spend $f_i$ credits and move to the next bay clockwise.
3. If they cannot pay $f_i$, the expedition ends immediately.

Compute the total number of shards bought.

**Input Format:-**

- The first line contains two integers $n$ and $T$.
- The second line contains $n$ integers $p_1, p_2, \dots, p_n$.
- The third line contains $n$ integers $f_1, f_2, \dots, f_n$.

**Output Format:-**

Print one integer: the total number of shards purchased.

**Constraints:-**

- $1 \le n \le 2 \cdot 10^5$
- $1 \le T \le 10^{18}$
- $1 \le p_i \le 10^9$
- $1 \le f_i \le 10^9$
**Examples:-**
 - **Input:**
```
8 25
1 1 1 1 1 1 1 1
1 2 3 4 5 6 7 8
```

 - **Output:**
```
6
```

 - **Input:**
```
20 50
2 5 2 5 2 5 1 1 3 3 2 2 8 1 1 4 4 2 6 2
1 1 2 2 1 1 3 3 1 1 2 2 9 1 1 4 1 2 1 7
```

 - **Output:**
```
11
```

**Note:-**
In the first example, $n=8$ and $T=25$. Since all $p_i=1$, the explorer buys a shard at every visited bay as long as they have at least $1$ credit.
- Start at bay $1$ with $25$: buy ($T=24$), pay $f_1=1$ and move ($T=23$).
- Bay $2$: buy ($T=22$), pay $f_2=2$ and move ($T=20$).
- Bay $3$: buy ($T=19$), pay $f_3=3$ and move ($T=16$).
- Bay $4$: buy ($T=15$), pay $f_4=4$ and move ($T=11$).
- Bay $5$: buy ($T=10$), pay $f_5=5$ and move ($T=5$).
- Bay $6$: buy ($T=4$), but cannot pay $f_6=6$, so the expedition ends here.
Thus, the total number of shards bought is $6$.

In the first example, $n=20$ and $T=50$. The explorer follows the same rule: at each bay $i$, they first buy if $T \ge p_i$, then attempt to pay $f_i$ to move; the expedition ends immediately when some $f_i$ is not affordable.
A key point is that even on the final bay where the explorer cannot pay the airlock fee, the shard purchase (if affordable) still happens before stopping, and counting all such purchases along the path gives a total of $11$ shards.