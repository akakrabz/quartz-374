---
title: "Last-day review: 57 short questions on dynamic programming, graph reductions and NP-hardness"
description: "A problem set for the day before the final (Fri Dec 11): 57 short questions with folded answers, mostly on Midterm 2 material. A warm-up on recurrences, 19 questions on dynamic programming, 16 on graph algorithms and graph transformations, 19 on NP-hardness with nine short reductions to write, and an easy-or-hard round. Every number, evaluation order and reduction in the answers is checked by a script."
tags: [exam, final, algorithms, midterm-2, complexity]
aliases: ["last-day review", "final last-day problem set"]
---

*Problem set · for Thursday, December 10, the day before the final (Fri Dec 11, 2026, 8–11 am) · mostly Midterm 2 material plus NP-hardness · worked practice finals: [[3-homework-and-exams/final-practice-1|1]] · [[3-homework-and-exams/final-practice-2|2]] · [[3-homework-and-exams/final-practice-3|3]] · [[0-toolkit/10-final-review|final review]] · [[0-toolkit/11-np-hardness-moves|NP-hardness: triggers and graph moves]] · [[0-toolkit/09-midterm-2-cheat-sheet|Midterm 2 cheat sheet]]*

> [!recipe] How to use it
> - About 90 minutes. Answer each question aloud or in two lines on paper, then open the answer.
> - The questions are meant to remind, not to trick: the answer is usually a definition, a recurrence, a construction or a running time you should be able to produce without thinking.
> - Put a mark next to every question you missed. Those are what to add to your cheat sheets tonight.
> - None of these is from a course exam; the worked examples are standard ones.

## W. Warm-up: recurrences

> [!question] W1 · Eight recurrences
> Give a tight bound for each. (a) $T(n) = 2T(n/2) + n$ · (b) $T(n) = 4T(n/2) + n$ · (c) $T(n) = T(n/2) + 1$ · (d) $T(n) = 3T(n/3) + n^2$ · (e) $T(n) = 2T(n/2) + 1$ · (f) $T(n) = T(n-1) + n$ · (g) $T(n) = 2T(n-1) + 1$ · (h) $T(n) = T(n/3) + T(2n/3) + n$

> [!solution]- Answer
> | | level sums of the recursion tree | $T(n)$ |
> |---|---|---|
> | (a) | all equal to $n$, $\log n$ levels | $\Theta(n\log n)$ |
> | (b) | $n, 2n, 4n, \dots$ grow; the leaves dominate: $4^{\log_2 n} = n^2$ | $\Theta(n^2)$ |
> | (c) | all equal to 1, $\log n$ levels | $\Theta(\log n)$ |
> | (d) | $n^2, \frac13n^2, \frac19n^2, \dots$ shrink; the root dominates | $\Theta(n^2)$ |
> | (e) | $1, 2, 4, \dots$ grow; $n$ leaves | $\Theta(n)$ |
> | (f) | $n + (n-1) + \dots + 1$ | $\Theta(n^2)$ |
> | (g) | $1, 2, 4, \dots$ over $n$ levels | $\Theta(2^n)$ |
> | (h) | every full level sums to $n$, depth between $\log_3 n$ and $\log_{3/2} n$ | $\Theta(n\log n)$ |

> [!question] W2 · The rule behind all of them
> For $T(n) = a\,T(n/b) + f(n)$, what do you compare, and what are the three outcomes?

> [!solution]- Answer
> Compare one level's sum with the next: $f(n)$ against $a\,f(n/b)$.
> - The sums **shrink** by a constant factor: the root dominates, $T(n) = \Theta(f(n))$.
> - The sums are **equal**: $T(n) = \Theta(f(n)\log n)$.
> - The sums **grow** by a constant factor: the leaves dominate, $T(n) = \Theta(n^{\log_b a})$.
>
> A geometric series is dominated by its largest term. → [[concepts/recursion-trees]]

## A. Dynamic programming

> [!question] A1 · What a dynamic-programming answer must contain
> List the parts of a complete answer, in the order you would write them.

> [!solution]- Answer
> 1. **The function in English**, with every parameter, in terms of the input (not of the algorithm), and the call that answers the question. "$\textsf{LIS}(i)$ = the length of the longest increasing subsequence of $A[i..n]$ that starts with $A[i]$; the answer is $\max_i \textsf{LIS}(i)$."
> 2. **The recurrence**, with its base cases.
> 3. **The memoization structure** (an array and its index ranges).
> 4. **The evaluation order** (which loop is outer, which way each index runs).
> 5. **The running time.**
>
> Parts 1 and 2 carry most of the points. A recurrence with no English description of what the function means loses points even when it is right. → [[0-toolkit/02-proof-templates#20-writing-up-a-dynamic-program|template]]

> [!question] A2 · Which description is acceptable?
> (i) "$\textsf{Opt}(i)$ is the best answer for $i$." (ii) "$\textsf{Opt}(i) = \max_{j \gt i}\,\textsf{Opt}(j) + 1$." (iii) "$\textsf{Opt}(i)$ is the length of the longest increasing subsequence of $A[i..n]$ that begins with $A[i]$."

> [!solution]- Answer
> Only **(iii)**. (i) does not say what is being optimized or over what part of the input. (ii) is a recurrence, not a description: it says how to compute the value, not what the value means. A description must let a reader check your recurrence without seeing your algorithm.

> [!question] A3 · Longest increasing subsequence
> Give the recurrence, the evaluation order and the time. What is the answer for $A = 3, 1, 4, 1, 5, 9, 2, 6$?

> [!solution]- Answer
> $\textsf{LIS}(i)$ = the length of the longest increasing subsequence of $A[i..n]$ that **starts with** $A[i]$.
> $$
> \textsf{LIS}(i) = 1 + \max\{\textsf{LIS}(j) \mid j \gt i \text{ and } A[j] \gt A[i]\}, \qquad \max\varnothing = 0 .
> $$
> Answer: $\max_i \textsf{LIS}(i)$. Fill $i$ from $n$ down to 1. Time $O(n^2)$: $n$ entries, $O(n)$ each.
>
> For the example the answer is **4**, for instance $1, 4, 5, 9$ or $3, 4, 5, 6$. → [[concepts/longest-increasing-subsequence]]

> [!question] A4 · Edit distance
> Give the function, the recurrence with base cases, the order and the time. What is the edit distance between FOOD and MONEY?

> [!solution]- Answer
> $\textsf{Edit}(i, j)$ = the edit distance between $A[1..i]$ and $B[1..j]$; the answer is $\textsf{Edit}(m, n)$.
> $$
> \textsf{Edit}(i, j) = \begin{cases} i & \text{if } j = 0\\ j & \text{if } i = 0\\ \min\{\textsf{Edit}(i-1, j) + 1,\ \textsf{Edit}(i, j-1) + 1,\ \textsf{Edit}(i-1, j-1) + [A[i]\ne B[j]]\} & \text{otherwise.}\end{cases}
> $$
> The three options are: delete $A[i]$, insert $B[j]$, match or substitute. Fill row by row, $i$ and $j$ increasing. Time $O(mn)$.
>
> FOOD → MONEY: **4**. → [[concepts/edit-distance]]

> [!question] A5 · Longest common subsequence
> Write the recurrence on suffixes. What is the answer for ABCBDAB and BDCABA?

> [!solution]- Answer
> $\textsf{LCS}(i, j)$ = the length of the longest common subsequence of $A[i..m]$ and $B[j..n]$; the answer is $\textsf{LCS}(1, 1)$.
> $$
> \textsf{LCS}(i, j) = \begin{cases} 0 & \text{if } i \gt m \text{ or } j \gt n\\ \max\{\textsf{LCS}(i+1, j),\ \textsf{LCS}(i, j+1),\ 1 + \textsf{LCS}(i+1, j+1)\} & \text{if } A[i] = B[j]\\ \max\{\textsf{LCS}(i+1, j),\ \textsf{LCS}(i, j+1)\} & \text{otherwise.}\end{cases}
> $$
> Fill $i$ and $j$ decreasing. Time $O(mn)$. The example's answer is **4** (BCBA, for instance).
>
> When the characters match, taking the maximum of all three options is always safe. Taking only $1 + \textsf{LCS}(i+1, j+1)$ is also correct here, but it is a greedy shortcut that needs its own proof.

> [!question] A6 · Subset sum
> Give the recurrence and the time for deciding whether some subset of $X[1..n]$ sums to $T$. Check it on $X = \{3, 5, 7, 12\}$ with $T = 15$ and $T = 13$. Is the algorithm polynomial?

> [!solution]- Answer
> $\textsf{SS}(i, t)$ = True if and only if some subset of $X[i..n]$ sums to $t$; the answer is $\textsf{SS}(1, T)$.
> $$
> \textsf{SS}(i, t) = \begin{cases} \text{True} & \text{if } t = 0\\ \text{False} & \text{if } t \gt 0 \text{ and } i \gt n\\ \textsf{SS}(i+1, t) \lor \big(X[i] \le t \land \textsf{SS}(i+1, t - X[i])\big) & \text{otherwise.}\end{cases}
> $$
> Fill $i$ decreasing; $t$ in any order, because both calls are in row $i + 1$. Time $O(nT)$.
>
> $T = 15$: yes ($3 + 12$). $T = 13$: no.
>
> **Not polynomial.** $T$ is written with about $\log_2 T$ bits, so $T$ can be exponential in the input size. $O(nT)$ is *pseudo-polynomial*, which is why this algorithm does not contradict the NP-hardness of subset sum. → [[concepts/subset-sum]]

> [!question] A7 · Reading the evaluation order off a recurrence
> $\textsf{Blah}(i, j)$ is defined for $i \lt j$ in terms of $\textsf{Blah}(i+1, j)$, $\textsf{Blah}(i, j-1)$ and $\textsf{Blah}(i+1, j-1)$, with base cases when $i \ge j$. In which order can the table be filled?

> [!solution]- Answer
> Every entry needs a **larger $i$** and a **smaller $j$**. So $i$ must run **downward** and $j$ **upward**: for example $i$ from $n$ down to 1 in the outer loop and $j$ from 1 up to $n$ in the inner loop. Filling by increasing length $j - i$ also works. Increasing $i$ fails: it reads row $i + 1$ before it is written.
>
> The rule: each index runs *toward* the entries that depend on it, away from the direction of the recursive calls.

> [!question] A8 · A meaningless recurrence, exam style
> $\textsf{Zap}(i, j) = 0$ if $i \gt n$ or $j \lt 0$, and otherwise $\textsf{Zap}(i, j) = A[i] + \max\{\textsf{Zap}(i+1, j),\ \textsf{Zap}(i+2, j-1)\}$. Describe how to compute $\textsf{Zap}(1, n)$ by memoization: the table, the order, the time.

> [!solution]- Answer
> - **Table:** a two-dimensional array $\textsf{Zap}[1..n,\ 0..n]$ (the base cases need no storage, or use rows $n+1, n+2$ and a column $-1$).
> - **Order:** both recursive calls have a larger first index, so $i$ runs from $n$ **down to 1** in the outer loop. Inside one row the order of $j$ does not matter.
> - **Time:** $O(n^2)$ entries, $O(1)$ each: $O(n^2)$.
>
> Check each dependency separately, and say so when an index is free.

> [!question] A9 · Splitting into palindromes
> Describe a dynamic program for the smallest number of palindromes that a string $A[1..n]$ can be split into. What is the answer for BUBBASEESABANANA?

> [!solution]- Answer
> $\textsf{MinPal}(i)$ = the smallest number of palindromes that $A[i..n]$ splits into; the answer is $\textsf{MinPal}(1)$.
> $$
> \textsf{MinPal}(i) = \begin{cases} 0 & \text{if } i \gt n\\ \min\{1 + \textsf{MinPal}(j+1) \mid i \le j \le n,\ A[i..j] \text{ is a palindrome}\} & \text{otherwise.}\end{cases}
> $$
> Fill $i$ decreasing. There are $O(n^2)$ pairs $(i, j)$; testing each palindrome directly takes $O(n)$, so $O(n^3)$ in all. With a table $\textsf{IsPal}(i, j) = (A[i] = A[j]) \land \textsf{IsPal}(i+1, j-1)$ computed first, the total is $O(n^2)$.
>
> The example: **3** (BUB · BASEESAB · ANANA).

> [!question] A10 · Text segmentation, and how to count instead of decide
> Given a subroutine $\textsf{IsWord}(i, j)$, decide whether $A[1..n]$ can be split into words. Then change the program to count the ways. How many ways for ARTISTOIL with the words ART, ARTIST, IS, OIL, TOIL?

> [!solution]- Answer
> $\textsf{Splittable}(i)$ = True if and only if $A[i..n]$ can be split into words.
> $$
> \textsf{Splittable}(i) = \begin{cases} \text{True} & \text{if } i \gt n\\ \bigvee_{j = i}^{n} \big(\textsf{IsWord}(i, j) \land \textsf{Splittable}(j+1)\big) & \text{otherwise.}\end{cases}
> $$
> Fill $i$ decreasing; $O(n^2)$ calls to $\textsf{IsWord}$.
>
> **To count:** replace True by 1, $\lor$ by $+$ and $\land$ by $\times$. **To optimize:** replace them by $\max$ or $\min$ and a sum. The subproblems stay the same.
>
> ARTISTOIL: **2** ways (ARTIST · OIL and ART · IS · TOIL).

> [!question] A11 · Dynamic programming on a tree
> Describe the program for the largest independent set in a rooted tree. What is the answer for this tree: the root $r$ has children $a, b$; $a$ has children $c, d, e$; $b$ has one child $f$; $f$ has children $g, h$?

> [!solution]- Answer
> Two values per vertex $v$, both about the subtree rooted at $v$:
> - $\textsf{In}(v)$ = the size of the largest independent set that **contains** $v$ $= 1 + \sum_{\text{children } w} \textsf{Out}(w)$;
> - $\textsf{Out}(v)$ = the size of the largest one that **excludes** $v$ $= \sum_{\text{children } w} \max\{\textsf{In}(w), \textsf{Out}(w)\}$.
>
> The answer is $\max\{\textsf{In}(r), \textsf{Out}(r)\}$. Evaluate in **postorder** (children before parents) and store the values at the vertices. Time $O(n)$.
>
> The example: **6**, for instance $\{r, c, d, e, g, h\}$. → [[concepts/dynamic-programming-on-trees]]

> [!question] A12 · Dynamic programming on a dag
> Give the recurrence and order for the longest path starting at each vertex of a dag with edge lengths. Find the longest path from $s$ in the dag with edges $s \to a$ (2), $s \to b$ (6), $a \to b$ (3), $a \to c$ (4), $b \to c$ ($-1$), $b \to t$ (2), $c \to t$ (5). Why does this fail in a graph with cycles?

> [!solution]- Answer
> $\textsf{LLP}(v)$ = the length of the longest path that starts at $v$.
> $$
> \textsf{LLP}(v) = \max\{\ell(v \to w) + \textsf{LLP}(w) \mid v \to w\}, \qquad \max\varnothing = 0 .
> $$
> Evaluate in **reverse topological order**, which is the postorder of a depth-first search. Time $O(V + E)$. Negative lengths are no problem.
>
> The example: **11**, along $s \to a \to c \to t$.
>
> With a cycle there is no order in which every entry is computed after the entries it needs, and the problem itself changes: the longest *simple* path in a general graph is NP-hard. → [[concepts/dynamic-programming-on-dags]]

> [!question] A13 · Two counting programs
> (a) In how many ways can you climb 10 stairs taking 1 or 2 steps at a time? (b) How many paths go from the top-left to the bottom-right cell of a $3 \times 3$ grid, moving only right or down, if the centre cell is blocked?

> [!solution]- Answer
> (a) $\textsf{Ways}(n) = \textsf{Ways}(n-1) + \textsf{Ways}(n-2)$ with $\textsf{Ways}(0) = \textsf{Ways}(1) = 1$: **89**.
>
> (b) $\textsf{Paths}(i, j) = 0$ for a blocked cell, 1 for the start, and otherwise $\textsf{Paths}(i-1, j) + \textsf{Paths}(i, j-1)$ (cells outside the grid count 0): **2**. Without the block it is 6.
>
> Counting programs add where optimizing programs take a maximum. They are otherwise the same.

> [!question] A14 · When greedy fails
> You must pay 6 with coins of value 1, 3 and 4, using as few coins as possible. What does "largest coin first" do, what is the optimum, and what is the dynamic program?

> [!solution]- Answer
> Greedy pays $4 + 1 + 1$: 3 coins. The optimum is $3 + 3$: **2** coins.
>
> $\textsf{MinCoins}(t)$ = the smallest number of coins that sum to $t$: $\textsf{MinCoins}(0) = 0$ and $\textsf{MinCoins}(t) = 1 + \min\{\textsf{MinCoins}(t - c) \mid c \text{ a coin},\ c \le t\}$. Fill $t$ increasing. Time $O(T \cdot \#\text{coins})$, pseudo-polynomial.
>
> On an exam, a greedy algorithm without a proof of correctness earns nothing. When in doubt, try every choice and take the best, which is what the recurrence does.

> [!question] A15 · Knapsack
> Items have weights $1, 3, 4, 5$ and values $1, 4, 5, 7$; the capacity is 7; each item may be used once. Give the recurrence, the time and the best value.

> [!solution]- Answer
> $\textsf{K}(i, w)$ = the largest total value of a subset of items $i..n$ with total weight at most $w$; the answer is $\textsf{K}(1, W)$.
> $$
> \textsf{K}(i, w) = \begin{cases} 0 & \text{if } i \gt n\\ \textsf{K}(i+1, w) & \text{if } w_i \gt w\\ \max\{\textsf{K}(i+1, w),\ v_i + \textsf{K}(i+1, w - w_i)\} & \text{otherwise.}\end{cases}
> $$
> Fill $i$ decreasing. Time $O(nW)$, pseudo-polynomial like subset sum. The example: **9** (the items of weight 3 and 4).

> [!question] A16 · Maximum subarray
> Find the largest sum of a non-empty contiguous subarray of $-2, 1, -3, 4, -1, 2, 1, -5, 4$, and give the program.

> [!solution]- Answer
> $\textsf{MaxEnd}(i)$ = the largest sum of a non-empty subarray that **ends at** position $i$: $\textsf{MaxEnd}(1) = A[1]$ and $\textsf{MaxEnd}(i) = A[i] + \max\{0, \textsf{MaxEnd}(i-1)\}$. The answer is $\max_i \textsf{MaxEnd}(i)$. Time $O(n)$.
>
> The example: **6** ($4, -1, 2, 1$).
>
> As in A3, the trick is to pin something down ("ends at $i$", "starts with $A[i]$") so that the subproblem knows enough about the choices already made.

> [!question] A17 · Running times at a glance
> Give the time. (a) A table indexed by $1 \le i \le j \le n$, each entry a minimum of 3 other entries. (b) The same table, each entry a minimum over all $k$ between $i$ and $j$. (c) A table indexed by $i \le n$ and $t \le T$, constant work per entry. (d) One entry per vertex of a tree, each a sum over its children.

> [!solution]- Answer
> Time = (number of entries) × (work per entry, not counting the recursive calls).
> (a) $O(n^2)$. (b) $O(n^2) \cdot O(n) = O(n^3)$. (c) $O(nT)$. (d) $O(n)$: summed over all vertices, the children are counted once each.

> [!question] A18 · Recovering the solution, not only its value
> Your table gives the length of the longest increasing subsequence. How do you output the subsequence itself?

> [!solution]- Answer
> Either store, with every entry, **which choice** achieved the maximum (here the index $j$), or walk back from the answer entry and at each step pick a choice that attains the stored value. Then follow the choices from the answer entry to a base case. The time does not change. Unless the question asks for the solution itself, the value is enough.

> [!question] A19 · How to find the subproblems
> You have a correct but exponential backtracking idea. What question turns it into a dynamic program?

> [!solution]- Answer
> **"What do I need to know about the choices already made in order to make the remaining ones?"** The answer is the list of parameters.
> - Longest increasing subsequence: the last element taken, so an index.
> - Knapsack: the items still available and the capacity left, so $(i, w)$.
> - Two tokens: both positions, so $(i, j)$.
>
> If the honest answer is "everything", make the decisions in a different order. The subproblems are almost always prefixes, suffixes or substrings of the input, subtrees, or one of these plus a small number.

## B. Graph algorithms and graph transformations

> [!question] B1 · What a graph-reduction answer must contain
> List the parts.

> [!solution]- Answer
> 1. **The vertices**, as explicit tuples built from the input.
> 2. **The edges**: directed or not, and their weights.
> 3. **The problem** to solve on this graph (reachability, shortest path, longest path in a dag, …) and how its answer answers the question.
> 4. **The algorithm**, named as a black box from the course. Do not re-explain it.
> 5. **The running time in terms of the input**, not of $V$ and $E$.
>
> → [[0-toolkit/02-proof-templates#22-solving-a-problem-by-graph-reduction|template]]

> [!question] B2 · Which algorithm, and how fast?
> (a) Can $t$ be reached from $s$? (b) Fewest edges from $s$ to $t$. (c) Shortest path, weights $\ge 0$. (d) Shortest path, some negative weights. (e) Shortest or longest path in a dag. (f) Shortest paths between all pairs. (g) Does a directed graph have a cycle? (h) An order of tasks that respects prerequisites. (i) Which vertices can reach each other in both directions?

> [!solution]- Answer
> | | algorithm | time |
> |---|---|---|
> | (a) | whatever-first search | $O(V + E)$ |
> | (b) | breadth-first search | $O(V + E)$ |
> | (c) | Dijkstra | $O(E\log V)$ |
> | (d) | Bellman–Ford (it also detects a negative cycle) | $O(VE)$ |
> | (e) | dynamic programming in topological order | $O(V + E)$ |
> | (f) | Floyd–Warshall | $O(V^3)$ |
> | (g) | depth-first search: a cycle exists exactly when there is a back edge | $O(V + E)$ |
> | (h) | topological sort (reverse postorder) | $O(V + E)$ |
> | (i) | strongly connected components | $O(V + E)$ |
>
> Use the simplest one that fits: Dijkstra on an unweighted graph or on a dag costs a point.

> [!question] B3 · Why not Dijkstra with a negative edge?
> Edges $s \to a$ (2), $s \to b$ (3), $b \to a$ ($-2$). What does Dijkstra report for $a$, and what is the true distance?

> [!solution]- Answer
> Dijkstra settles $a$ first, at distance 2, and never revisits it. The true distance is $3 - 2 = 1$, through $b$. With negative edges use Bellman–Ford, or dynamic programming if the graph is a dag. Likewise, breadth-first search gives shortest paths only when every edge counts the same.

> [!question] B4 · A puzzle as a graph
> A token starts on the first square of the row $4, 2, 1, 2, 3, 1, 9$. In one move it jumps left or right by the number it stands on, and it may not leave the row. Describe an algorithm for the fewest moves to reach the last square, for a row of $n$ numbers. What is the answer here?

> [!solution]- Answer
> - **Vertices:** the squares $1..n$.
> - **Edges:** $i \to i + A[i]$ and $i \to i - A[i]$, when the target is between 1 and $n$. Directed, unweighted.
> - **Problem:** the fewest edges from 1 to $n$.
> - **Algorithm:** breadth-first search from 1.
> - **Time:** $n$ vertices, at most $2n$ edges: $O(n)$.
>
> Here: **5** moves, $1 \to 5 \to 2 \to 4 \to 6 \to 7$.
>
> Whenever a problem has "configurations" and "moves", the configurations are the vertices and the moves are the edges. With two tokens the vertices are pairs of squares ([[3-homework-and-exams/final-practice-2#problem-2--two-tokens-one-direction|practice final 2, Problem 2]]).

> [!question] B5 · Layers that count modulo 3
> Describe an algorithm for the shortest walk from $s$ to $t$ in a directed graph whose number of edges is divisible by 3.

> [!solution]- Answer
> - **Vertices:** $(v, r)$ for every vertex $v$ and $r \in \{0, 1, 2\}$: "at $v$ after a number of steps that is $r$ modulo 3".
> - **Edges:** $(u, r) \to (v, (r + 1) \bmod 3)$ for every edge $u \to v$.
> - **Problem:** the shortest path from $(s, 0)$ to $(t, 0)$, by breadth-first search.
> - **Time:** $3V$ vertices and $3E$ edges: $O(V + E)$.
>
> A walk in the original graph may repeat vertices; in the layered graph it becomes an ordinary path.

> [!question] B6 · At most $k$ of something
> Edges are red or black and have weights $\ge 0$. Find the shortest path from $s$ to $t$ that uses at most $k$ red edges.

> [!solution]- Answer
> - **Vertices:** $(v, j)$ for $0 \le j \le k$: "at $v$, having used $j$ red edges".
> - **Edges:** a black edge $u \to v$ gives $(u, j) \to (v, j)$ for every $j$; a red edge gives $(u, j) \to (v, j + 1)$ for $j \lt k$. Same weights.
> - **Problem:** the shortest path from $(s, 0)$ to any of $(t, 0), \dots, (t, k)$, by Dijkstra.
> - **Time:** $(k + 1)V$ vertices and at most $(k + 1)E$ edges: $O(kE\log V)$.
>
> For "exactly $k$", read off $(t, k)$ only.

> [!question] B7 · One edge for free
> You have one coupon that makes a single edge of your choice cost 0. Find the cheapest path from $s$ to $t$ (weights $\ge 0$).

> [!solution]- Answer
> Two layers: $(v, 0)$ = coupon unused, $(v, 1)$ = coupon used. Every edge $u \to v$ of weight $w$ gives $(u, 0) \to (v, 0)$ and $(u, 1) \to (v, 1)$ with weight $w$, and $(u, 0) \to (v, 1)$ with weight 0. Dijkstra from $(s, 0)$; the answer is the smaller of the distances to $(t, 0)$ and $(t, 1)$. Time $O(E\log V)$.
>
> This is B6 with $k = 1$ and a changed weight on the edges between layers.

> [!question] B8 · Remembering the last step
> Edges are red or black. Find the shortest walk from $s$ to $t$ that never uses two red edges in a row.

> [!solution]- Answer
> - **Vertices:** $(v, b)$ with $b = 1$ if the edge just used was red, and $b = 0$ otherwise. Start at $(s, 0)$.
> - **Edges:** a black edge $u \to v$ gives $(u, 0) \to (v, 0)$ and $(u, 1) \to (v, 0)$; a red edge gives only $(u, 0) \to (v, 1)$.
> - Dijkstra from $(s, 0)$ to the nearer of $(t, 0)$ and $(t, 1)$. Time $O(E\log V)$.
>
> The second coordinate holds exactly what the rule needs to know about the past. The same idea handles "colors must alternate" and "no two left turns in a row".

> [!question] B9 · Costs on vertices
> Each vertex $v$ has a cost $c(v) \ge 0$, paid when the path visits it. Find the cheapest path from $s$ to $t$.

> [!solution]- Answer
> Give every edge $u \to v$ the weight $c(v)$, run Dijkstra from $s$, and add $c(s)$ to the distance of $t$. Entering $v$ is what costs $c(v)$, so the cost belongs on the edges that enter $v$. (Splitting each vertex into $v_{in} \to v_{out}$ with weight $c(v)$ also works.)

> [!question] B10 · Reversing the graph, and required stops
> (a) Find the distance from **every** vertex to $t$ in a directed graph. (b) Find the shortest path from $s$ to $t$ that passes through a given vertex $x$. (c) … that uses a given edge $u \to v$.

> [!solution]- Answer
> (a) Reverse every edge and run one Dijkstra **from** $t$.
> (b) $\textit{dist}(s, x) + \textit{dist}(x, t)$: one Dijkstra from $s$ and one from $x$.
> (c) $\textit{dist}(s, u) + w(u \to v) + \textit{dist}(v, t)$: one Dijkstra from $s$ and one from $t$ in the reversed graph.
>
> The pieces may share vertices, so the result is a shortest *walk*; with weights $\ge 0$ that is what is wanted.

> [!question] B11 · Several starting points
> A city has several fire stations. For every intersection, find the distance from its nearest station.

> [!solution]- Answer
> Add a new vertex $s^*$ with an edge of weight 0 to every station and run **one** Dijkstra from $s^*$. The distance of $v$ from $s^*$ is its distance from the nearest station. Time $O(E\log V)$, not one run per station.

> [!question] B12 · Products instead of sums
> Each edge works with probability $p(e)$, independently. Find the path from $s$ to $t$ most likely to work.

> [!solution]- Answer
> Maximizing $\prod p(e)$ is minimizing $\sum -\log p(e)$. Give each edge the weight $-\log p(e)$, which is $\ge 0$ because $p(e) \le 1$, and run Dijkstra. Time $O(E\log V)$.

> [!question] B13 · The time in the input's own terms
> Give $V$, $E$ and the time. (a) Breadth-first search in an $n \times n$ grid maze. (b) The two-token game on rows of length $n$. (c) B6 on a graph with $n$ vertices and $m$ edges.

> [!solution]- Answer
> (a) $V = n^2$, $E \le 4n^2$: $O(n^2)$. (b) $V = n^2$ pairs, $E \le 2n^2$: $O(n^2)$. (c) $(k+1)n$ vertices, $(k+1)m$ edges: $O(km\log n)$. An answer left as "$O(V + E)$" for a graph you built yourself is not finished.

> [!question] B14 · True or false: searching and dags
> 1. A directed graph has a cycle if and only if depth-first search finds a back edge.
> 2. Every dag has exactly one topological order.
> 3. Reversing a postorder of a dag gives a topological order.
> 4. Every dag with at least one vertex has a source and a sink.
> 5. Breadth-first search finds shortest paths in a graph with edge weights.
> 6. An undirected graph can be 2-colored if and only if it has no cycle of odd length, and this can be tested in linear time.
> 7. A connected undirected graph with no cycles has exactly $V - 1$ edges.

> [!solution]- Answers
> 1. **True.**
> 2. **False.** $a \to b$, $a \to c$, $b \to d$, $c \to d$ has two: $a, b, c, d$ and $a, c, b, d$.
> 3. **True.**
> 4. **True.** Follow edges forward from any vertex until you get stuck: a sink. Backward: a source.
> 5. **False**, unless all weights are equal.
> 6. **True.** Breadth-first search colors each vertex opposite to its parent and checks every edge: $O(V + E)$.
> 7. **True.** It is a tree.

> [!question] B15 · Every dynamic program is a path problem in a dag
> Describe edit distance as a shortest-path problem.

> [!solution]- Answer
> Vertices: the pairs $(i, j)$ with $0 \le i \le m$ and $0 \le j \le n$. Edges: $(i-1, j) \to (i, j)$ and $(i, j-1) \to (i, j)$ with weight 1, and $(i-1, j-1) \to (i, j)$ with weight 0 if $A[i] = B[j]$ and 1 otherwise. The edit distance is the shortest path from $(0, 0)$ to $(m, n)$.
>
> The graph is a dag; a valid evaluation order of the table is a topological order of this dag. That is why "dynamic programming in topological order" (B2(e)) and "fill the table row by row" are the same algorithm.

> [!question] B16 · Name the transformation
> Which trick fits? (a) "The route may use at most two flights." (b) "A toll is paid on entering each city." (c) "Any of three warehouses may supply the store." (d) "The robot may not turn left twice in a row." (e) "The route must cross the bridge from $u$ to $v$." (f) "The battery level changes on every road and must never drop below 0." (g) "Both players move at the same time."

> [!solution]- Answer
> (a) Layers counting flights, 0 to 2 (B6). (b) Vertex costs on entering edges (B9). (c) A super-source (B11). (d) Remember the last move (B8). (e) Distance to $u$, the bridge, distance from $v$ (B10). (f) Vertices (place, battery level). (g) Vertices are pairs of positions (B4).
>
> The common idea: **add to the vertex whatever the rule needs to remember.** → [[concepts/graph-reductions]]

## C. NP-hardness

> [!question] C1 · Four definitions
> Define P, NP, NP-hard and NP-complete in one line each.

> [!solution]- Answer
> - **P:** decision problems solvable in polynomial time.
> - **NP:** decision problems whose yes answers can be **verified** in polynomial time, given a certificate.
> - **NP-hard:** every problem in NP reduces to it in polynomial time. A polynomial-time algorithm for it would give P = NP.
> - **NP-complete:** NP-hard and in NP.
>
> P is inside NP. An NP-hard problem need not be in NP. → [[concepts/np-hardness]]

> [!question] C2 · What a reduction tells you
> There is a polynomial-time reduction from $A$ to $B$. Assume P ≠ NP. True or false?
> 1. If $B$ is in P, then $A$ is in P.
> 2. If $A$ is NP-hard, then $B$ is NP-hard.
> 3. If $B$ is NP-hard, then $A$ is NP-hard.
> 4. If $A$ is in P, then $B$ is in P.
> 5. Every string in $A$ is in $B$.
> 6. If $B$ is decidable, then $A$ is decidable.

> [!solution]- Answers
> 1. **True.** Solve $A$ by transforming the input and solving $B$.
> 2. **True.** This is how NP-hardness proofs work.
> 3. **False.** Wrong direction: every easy problem reduces to a hard one.
> 4. **False.** Same reason.
> 5. **False.** A reduction transforms instances; it is not an inclusion.
> 6. **True.**
>
> "$A$ reduces to $B$" means "$B$ is at least as hard as $A$". Easiness travels from $B$ back to $A$; hardness travels from $A$ forward to $B$. → [[concepts/polynomial-time-reductions]]

> [!question] C3 · Which way round?
> To prove that a new problem $X$ is NP-hard, do you reduce $X$ to 3SAT or 3SAT to $X$? What would the other direction prove?

> [!solution]- Answer
> Reduce **3SAT (or another known NP-hard problem) to $X$**: show how an algorithm for $X$ would solve the known problem. Reducing $X$ to 3SAT only shows that $X$ is no harder than 3SAT, which is true of every problem in NP, sorting included.

> [!question] C4 · The parts of an NP-hardness proof
> List them, with the points.

> [!solution]- Answer
> 1. "I reduce from …", a known NP-hard problem that fits (1 point).
> 2. **The reduction:** from an *arbitrary* instance of the known problem, build an instance of $X$ (2 points for a sound structure, 2 for being correct).
> 3. **⟹:** a solution of the known instance gives a solution of the built instance (2 points).
> 4. **⟸:** *any* solution of the built instance gives a solution of the known instance (2 points).
> 5. "The reduction takes polynomial time" (1 point).
>
> → [[0-toolkit/02-proof-templates#23-proving-a-problem-np-hard|template]] · [[0-toolkit/06-how-exams-are-graded#14-np-hardness|rubric]]

> [!question] C5 · Certificates
> What is the certificate that shows each problem is in NP? (a) Independent set, (b) Hamiltonian cycle, (c) 3-coloring, (d) 3SAT, (e) subset sum.

> [!solution]- Answer
> (a) The $k$ vertices; check that no edge joins two of them. (b) The vertices in cycle order; check each consecutive pair is an edge and every vertex appears once. (c) The color of each vertex; check every edge. (d) The value of each variable; check every clause. (e) The subset; add it up.
>
> In each case the certificate is the solution itself and checking it takes polynomial time. A no answer has no such certificate. An NP-hardness proof does not need this part; "NP-complete" does.

> [!question] C6 · Triggers: which known problem would you reduce from?
> (a) Seat all the guests around one round table so that neighbours are friends. (b) Choose at least $k$ courses, no two of which clash. (c) Put cameras on as few junctions as possible so that every street has a camera at one of its ends. (d) Schedule the exams in three slots so that no student has two exams in the same slot. (e) Find $k$ people who all know one another. (f) Split the bills into two piles of equal total. (g) Set each switch on or off so that every lamp has at least one of its three conditions met. (h) Put the tasks in one line so that consecutive tasks are compatible.

> [!solution]- Answer
> (a) Hamiltonian cycle. (b) Independent set. (c) Vertex cover. (d) 3-coloring. (e) Clique. (f) Partition or subset sum. (g) 3SAT. (h) Hamiltonian path.
>
> Look at what a solution *is*: an ordering, a large set, a small set, a grouping, yes/no choices, numbers. → [[0-toolkit/11-np-hardness-moves#3-triggers-which-known-problem-to-reduce-from|trigger table]]

> [!question] C7 · Which move repairs it?
> The new problem is a known one plus an extra condition. Name the graph move. (a) "… on exactly half of the vertices." (b) "… and every chosen vertex has degree at least $k$." (c) "One more color is allowed." (d) "Two cycles that together cover every vertex." (e) "A set with at most one edge inside." (f) "Pairwise adjacent" where the known problem says "pairwise non-adjacent". (g) "A path between two given vertices." (h) "No triangle inside" where the known problem says "no edge inside".

> [!solution]- Answer
> (a) Pad with universal and isolated vertices; solve an equation for how many. (b) Hang $k$ pendant vertices on every vertex. (c) Add an apex, a vertex joined to everything. (d) Two disjoint copies of the graph. (e) Add a disjoint edge that uses up the allowance (C15). (f) The complement graph. (g) Add $s$ and $t$, each joined to every vertex (C16). (h) A gadget on every edge.
>
> → [[0-toolkit/11-np-hardness-moves#4-the-moves-and-the-sentence-that-makes-each-one-safe|the moves, with the sentence that proves each one safe]]

The next nine questions each ask for a reduction. Write the construction and one sentence for each direction before you open the answer.

> [!question] C8 · Independent set → vertex cover
> Vertex cover: given $G$ and $k$, is there a set of $k$ vertices that touches every edge?

> [!solution]- Answer
> **Same graph, new number.** Given $(G, k)$ for independent set, output $(G, n - k)$.
> $S$ is independent ⟺ no edge has both ends in $S$ ⟺ every edge has an end in $V \setminus S$ ⟺ $V \setminus S$ is a vertex cover. So an independent set of size $k$ exists exactly when a vertex cover of size $n - k$ does. Both directions are this one sentence.

> [!question] C9 · Independent set → clique
> Clique: given $G$ and $k$, are there $k$ pairwise adjacent vertices?

> [!solution]- Answer
> **Complement.** Output $(\overline G, k)$, where $\overline G$ has an edge exactly where $G$ has none. A set is independent in $G$ exactly when it is a clique in $\overline G$. Building $\overline G$ takes $O(n^2)$ time.

> [!question] C10 · Hamiltonian path → Hamiltonian cycle
> Both in undirected graphs.

> [!solution]- Answer
> **One vertex joined to everything.** Given $G$ (with at least 2 vertices), add a vertex $z$ adjacent to every vertex of $G$.
> ⟹ A Hamiltonian path $v_1, \dots, v_n$ of $G$ closes into the cycle $z, v_1, \dots, v_n, z$.
> ⟸ Delete $z$ from a Hamiltonian cycle of the new graph: what is left visits every vertex of $G$ once, in a path.

> [!question] C11 · Hamiltonian cycle → Hamiltonian path
> The other direction is harder: a path has two loose ends.

> [!solution]- Answer
> Given $G$ (at least 3 vertices), pick a vertex $v$. Add a copy $v'$ with the same neighbours as $v$, a vertex $s$ adjacent only to $v$, and a vertex $t$ adjacent only to $v'$.
> ⟹ A Hamiltonian cycle $v, x_1, \dots, x_{n-1}, v$ gives the path $s, v, x_1, \dots, x_{n-1}, v', t$; the step $x_{n-1} \to v'$ exists because $x_{n-1}$ is a neighbour of $v$.
> ⟸ $s$ and $t$ have degree 1, so a Hamiltonian path of the new graph runs $s, v, \dots, v', t$. The vertex just before $v'$ is a neighbour of $v'$, hence of $v$: the middle part closes into a Hamiltonian cycle of $G$.
>
> The pendant vertices $s$ and $t$ **force** where the path begins and ends.

> [!question] C12 · Longest path
> Given $G$ and $k$, is there a simple path with at least $k$ edges? Prove this NP-hard.

> [!solution]- Answer
> **The known problem is a special case.** Reduce from Hamiltonian path: given $G$ with $n$ vertices, output $(G, n - 1)$. A simple path with $n - 1$ edges visits all $n$ vertices, so it is a Hamiltonian path, and conversely.
>
> When the new problem has a parameter, first ask whether some value of it gives a known problem. Then the graph does not change at all. The same works for "a spanning tree with at most $L$ leaves" ($L = 2$ is a Hamiltonian path).

> [!question] C13 · Vertex cover → dominating set
> A *dominating set* is a set $D$ of vertices such that every vertex is in $D$ or adjacent to a vertex of $D$. Given $G$ and $k$, is there one of size at most $k$?

> [!solution]- Answer
> $H = G$ fails: in a triangle, one vertex dominates everything, but a vertex cover needs two. The rule changed from "every **edge** is touched" to "every **vertex** is touched", so give every edge a vertex of its own.
>
> **A gadget on every edge.** Given $(G, k)$: delete the isolated vertices of $G$ (they are in no edge). For every edge $uv$ add a new vertex $w_{uv}$ adjacent to $u$ and $v$. Output $(H, k)$.
> ⟹ A vertex cover $C$ contains an end of every edge, so it dominates every $w_{uv}$; and every old vertex has an edge, one of whose ends is in $C$.
> ⟸ In a dominating set of $H$, replace each $w_{uv}$ by $u$: it dominates everything $w_{uv}$ did. Now the set lies in $V$, and each $w_{uv}$ can only be dominated by $u$ or $v$: every edge has an end in the set.

> [!question] C14 · Clique → third-clique
> Third-clique: given a graph whose number of vertices is a multiple of 3, does it have a clique on exactly one third of its vertices?

> [!solution]- Answer
> **Pad and solve.** With $x$ universal vertices (joined to everything) and $z$ isolated ones, we need $k + x = \frac13(n + x + z)$. Take $x = n - k$ and $z = n + k$: the target is $n$ and the graph has $3n$ vertices.
> ⟹ A clique of size $k$ plus the $n - k$ universal vertices is a clique of size $n$.
> ⟸ A clique of size $n \ge 2$ contains no isolated vertex and at most $n - k$ universal ones, so at least $k$ of its vertices are in $G$, pairwise adjacent.
>
> This is half-clique ([[0-toolkit/11-np-hardness-moves#b-half-clique-lab-13b-3-pad-and-solve-for-the-counts|Lab 13b]]) with a different equation.

> [!question] C15 · Independent set → almost-independent set
> A set is *almost independent* if at most one edge has both ends in it. Given $G$ and $k$, is there an almost-independent set of $k$ vertices?

> [!solution]- Answer
> $H = G$ fails: the two ends of a single edge are almost independent and not independent. The new problem has an allowance of one edge, so **use the allowance up**.
>
> Given $(G, k)$: add two new vertices $a, b$ joined to each other and to nothing else. Output $(H, k + 2)$.
> ⟹ An independent set $S$ of size $k$ plus $a$ and $b$ has $k + 2$ vertices and exactly one edge inside, $ab$.
> ⟸ Let $T$ be almost independent with $k + 2$ vertices. If it contains both $a$ and $b$, its one allowed edge is $ab$, so the other $k$ vertices are independent in $G$. Otherwise at least $k + 1$ of its vertices are in $G$ with at most one edge among them; drop one end of that edge and at least $k$ independent vertices remain.

> [!question] C16 · Hamiltonian path → Hamiltonian path between two given vertices
> Given $G$ and two vertices $s, t$, is there a Hamiltonian path from $s$ to $t$?

> [!solution]- Answer
> Given $G$: add two new vertices $s$ and $t$, each adjacent to every vertex of $G$ and not to each other. Output $(H, s, t)$.
> ⟹ Put $s$ in front of a Hamiltonian path of $G$ and $t$ behind it.
> ⟸ Remove the two ends of a Hamiltonian path from $s$ to $t$: the rest visits every vertex of $G$ once.

> [!question] C17 · Find the flaw
> Each argument is wrong. Say why.
> 1. "Half-clique is NP-hard: given a half-clique instance $H$ with $2n$ vertices, output the clique instance $(H, n)$."
> 2. "Given $G$ and $k$, let $S$ be an independent set of size $k$, and attach $k$ pendant vertices to each vertex of $S$."
> 3. "Two disjoint independent sets of size $k$ is NP-hard: let $H$ be two disjoint copies of $G$. If $G$ has an independent set of size $k$, then $H$ has two disjoint ones."
> 4. "Add one new vertex for every subset of $V$."

> [!solution]- Answers
> 1. **Wrong direction.** It reduces the new problem to the known one, which shows only that half-clique is no harder than clique.
> 2. **It uses the solution.** The reduction is given only $G$ and $k$; it does not know $S$, or whether one exists.
> 3. **Only one direction, and the other is false.** If $G$ is a single edge and $k = 2$, $G$ has no independent set of size 2, but the two copies have two disjoint ones: the two left ends and the two right ends. The working gadget joins a second part completely to $G$ ([[3-homework-and-exams/final-practice-2#problem-3--np-hardness-choose-one|practice final 2, Problem 3]]).
> 4. **Not polynomial.** That is $2^n$ vertices.

> [!question] C18 · Subset sum has an $O(nT)$ algorithm and is NP-hard. Why is P = NP not proved?
> One sentence.

> [!solution]- Answer
> $O(nT)$ is polynomial in the *value* of $T$ but exponential in the number of bits used to write $T$, and the reductions that make subset sum hard produce numbers with many digits. The same holds for knapsack's $O(nW)$ and for any algorithm whose time depends on a number in the input and not on its length.

> [!question] C19 · True or false: the last round
> Assume P ≠ NP.
> 1. Every NP-hard problem is in NP.
> 2. Every problem in P is in NP.
> 3. If one NP-hard problem has a polynomial-time algorithm, then P = NP.
> 4. NP stands for "not polynomial".
> 5. If the decision version of a problem is NP-hard, so is the optimization version.
> 6. If a problem is NP-hard, every special case of it is hard.
> 7. Finding a clique of size 3 is NP-hard.

> [!solution]- Answers
> 1. **False.** The halting problem is NP-hard and not even decidable.
> 2. **True.** The verifier ignores the certificate and solves the problem.
> 3. **True.** Every problem in NP reduces to it.
> 4. **False.** Nondeterministic polynomial time: yes answers can be verified quickly.
> 5. **True.** The optimum answers the decision question.
> 6. **False.** Independent set is NP-hard in general and takes linear time in a tree (A11).
> 7. **False.** Try all triples: $O(n^3)$. Clique is hard when $k$ is part of the input.

## D. Easy or hard?

> [!question] D1 · Twelve problems
> For each, say "polynomial" with the algorithm and time, or "NP-hard" with the problem you would reduce from.
> 1. The largest independent set in a tree.
> 2. The largest independent set in a graph.
> 3. The longest path in a dag.
> 4. The longest simple path in a graph.
> 5. The shortest path with negative edges and no negative cycle.
> 6. Is the graph 2-colorable?
> 7. Is the graph 3-colorable?
> 8. Does a subset of $n$ numbers sum to $T$?
> 9. Does the graph contain any cycle?
> 10. Does the graph contain a cycle through every vertex?
> 11. The smallest vertex cover in a tree.
> 12. The shortest walk from $s$ to $t$ that uses at most $k$ red edges.

> [!solution]- Answers
> | | answer |
> |---|---|
> | 1 | polynomial: dynamic programming on the tree, $O(n)$ (A11) |
> | 2 | NP-hard (it *is* independent set; from 3SAT) |
> | 3 | polynomial: dynamic programming in topological order, $O(V + E)$ (A12) |
> | 4 | NP-hard, from Hamiltonian path (C12) |
> | 5 | polynomial: Bellman–Ford, $O(VE)$ |
> | 6 | polynomial: breadth-first search, $O(V + E)$ |
> | 7 | NP-hard (3-coloring, from 3SAT) |
> | 8 | NP-hard; the $O(nT)$ program is pseudo-polynomial (A6, C18) |
> | 9 | polynomial: depth-first search, $O(V + E)$ |
> | 10 | NP-hard (Hamiltonian cycle) |
> | 11 | polynomial: $n$ minus the largest independent set (C8), so $O(n)$ |
> | 12 | polynomial: Dijkstra in $k + 1$ layers, $O(kE\log V)$ (B6) |
>
> The pattern: **a tree, a dag or a fixed small parameter makes a problem easy; "every vertex", "largest set" or "exact total" in a general graph makes it hard.**

## Related

[[0-toolkit/10-final-review|Final review]] · [[0-toolkit/09-midterm-2-cheat-sheet|Midterm 2 cheat sheet]] · [[0-toolkit/08-review-algorithms|Midterm 2 review]] · [[0-toolkit/11-np-hardness-moves|NP-hardness: triggers and graph moves]] · [[concepts/dynamic-programming]] · [[concepts/graph-reductions]] · [[concepts/np-hardness]] · the practice finals: [[3-homework-and-exams/final-practice-1|1]], [[3-homework-and-exams/final-practice-2|2]], [[3-homework-and-exams/final-practice-3|3]]

### Sources for this page
Written for this site on December 10, 2026; no question is taken from a course exam, homework or lab. The worked examples are standard ones: FOOD and MONEY, BUBBASEESABANANA and ARTISTOIL are from Erickson's *Algorithms*, Chapters 2 and 3; the reductions C8 to C11 and C13 are classical. Checked by `tools/checks/last_day.py` (51 checks): the recurrences numerically; every dynamic-programming example by its recurrence and by exhaustive search; both evaluation orders with a read-before-write guard; each graph transformation against exhaustive search on random small graphs; the reductions C8 to C16 on all graphs with up to 5 vertices (up to 4 for C14); the counterexample of C17.
