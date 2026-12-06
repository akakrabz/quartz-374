---
title: "Final exam practice test 2 — solutions"
description: "Seven problems in the final's format, solved: a fooling set for 'the first run is as long as the number of runs', and a language of runs that turns out to be 'even length'; two tokens moving in lockstep (reachability in a graph of pairs); mostly independent sets (from independent set, with a clique of fillers) or two disjoint independent sets (from independent set, by a join); longest palindromic and double-palindromic subsequences; the largest complete subtree of a binary tree; and twenty true/false items on recurrences, dags, depth-first search, an evaluation order, a correct undecidability reduction, Kleene star and reductions."
tags: [exam, final, algorithms, np-hardness, undecidability, regular]
---

*Final exam practice test 2 · CS/ECE 374 A, Fall 2026 · seven problems in 180 minutes · the other tests: [[3-homework-and-exams/final-practice-1|test 1]], [[3-homework-and-exams/final-practice-3|test 3]] · the plan and the problem types: [[0-toolkit/10-final-review|final exam review]] · how it is graded: [[0-toolkit/06-how-exams-are-graded|rubrics]]*

> [!note] Where these solutions come from
> No official solutions had been posted when this page was written (Dec 5). The course goes over this test in the last lecture, Tue Dec 8, and posts handwritten solutions late that evening; compare with them then. Every algorithm, reduction, automaton and fooling set here is checked against brute force by `tools/checks/exams_final.py`. Each answer is folded: work the problem first.
>
> **Checked against Fall 2025 (Dec 6).** The Fall 2025 course used this same test, and its instructor worked all of it in her last lecture and a follow-up video ([[5-lecture-log/fa25/2025-12-09|Fall 2025 review day]], spoilers). Every answer here agrees with hers except 6(a)2, which now follows her answer; see [[#checked-against-the-fall-2025-walkthrough|the comparison at the end]].

> [!abstract] In one breath
> **Problem 1**: $\mathtt{0}^+$ fools "first run = number of runs" with a suffix of $i-1$ one-symbol runs; and "an even number of odd-length runs" is just **even length**, since the number of odd runs has the parity of the total length. **Problem 2** is reachability from $(1, 1)$ to $(n, n)$ in a graph whose vertices are pairs of token positions, $O(n^2)$. **Problem 3**: add a clique of $k-1$ fillers and ask for a mostly independent set of size $2k-1$; or join $G$ to $k$ new independent vertices. **Problem 4** is the interval DP for the longest palindromic subsequence, then the best split point for two palindromes. **Problem 5**: the largest complete subtree rooted at $v$ has depth $1 + \min$ of its children's. **Problems 6–7** are true/false: one subtle $O(\cdot)$, an evaluation order that runs the wrong way, a reduction that is *correct* this time, closure of decidable languages under star, and what a reduction does and does not transfer.

## Problem 1 — Runs: a fooling set and a surprise

> [!question] Problem 1
> A **run** in $w\in\{\mathtt{0},\mathtt{1}\}^*$ is a maximal substring of equal symbols; $\mathtt{00011111110000} = \mathtt{000}\bullet\mathtt{1111111}\bullet\mathtt{0000}$ has three runs.
>
> **(a)** $L_a$ is the set of non-empty strings in which the length of the first run equals the number of runs: it contains $\mathtt{0}$, $\mathtt{1100000}$ and $\mathtt{0001110}$, but not $\mathtt{000111}$, $\mathtt{100011}$ or $\varepsilon$. Prove that $L_a$ is not regular.
>
> **(b)** $L_b$ is the set of strings with an even number of odd-length runs: it contains $\mathtt{010111}$, $\mathtt{1111}$ and $\varepsilon$, but not $\mathtt{0011100}$ or $\mathtt{11110}$. Describe a DFA or NFA for $L_b$ (mnemonic state names) and give a regular expression for it.

> [!tip] Recognize it
> (a) compares a length with a count: not regular, by a fooling set ([[0-toolkit/02-proof-templates#7-fooling-set-proof|template]]). Fix the first run with the fooling strings and supply the right number of extra runs in the suffix. (b) Before building a big "parity of this, parity of that" machine, test small cases: the examples all have even length. Why? The sum of the run lengths is $|w|$, and a sum of integers is odd exactly when an odd number of them are odd.

> [!key]- Answer (a)
> Let $F = \mathtt{0}^+ = \{\mathtt{0}^i \mid i\ge 1\}$. For distinct $x = \mathtt{0}^i$ and $y = \mathtt{0}^j$ in $F$, let $z$ be the alternating string $\mathtt{1010}\cdots$ of length $i-1$ that starts with $\mathtt{1}$ ($z = \varepsilon$ when $i = 1$); it consists of $i-1$ runs of length 1.
> - $xz = \mathtt{0}^iz$ has first run $\mathtt{0}^i$ (the next symbol, if any, is $\mathtt{1}$) and $1 + (i - 1) = i$ runs, so $xz\in L_a$.
> - $yz = \mathtt{0}^jz$ also has $i$ runs, but its first run has length $j\ne i$, so $yz\notin L_a$.
>
> So $F$ is an infinite fooling set for $L_a$, and $L_a$ is not regular. $\blacksquare$

> [!key]- Answer (b)
> **Key fact.** The run lengths of $w$ add up to $|w|$, and a sum is even exactly when it has an even number of odd terms. So $w\in L_b$ **if and only if $|w|$ is even.**
>
> **DFA.** Two states: $\textsf{even}$ (start, accepting: an even number of symbols read, hence an even number of odd runs so far) and $\textsf{odd}$; every symbol switches between them.
>
> **Regular expression.** $\big((\mathtt{0} + \mathtt{1})(\mathtt{0} + \mathtt{1})\big)^*$.

> [!trap] Where the points go
> - (a): a suffix like $\mathtt{1}^{i}$ gives only two runs and works for no $i > 2$. The suffix must create the right *number of runs*, so it alternates.
> - (b): the nine-state machine that tracks the current symbol, the parity of the current run and the parity of the odd runs is correct too, but slow to write and easy to get wrong; the two-state answer is what the problem is fishing for.

> [!exam] How this is graded
> (a) fooling-set rubric ([[0-toolkit/06-how-exams-are-graded#7-fooling-sets|§7]]). (b) DFA rubric ([[0-toolkit/06-how-exams-are-graded#6-dfas-and-nfas|§6]]) and regular-expression rubric ([[0-toolkit/06-how-exams-are-graded#5-regular-expressions-and-grammars|§5]]); the state names *are* the explanation, so name them for what they mean.

## Problem 2 — Two tokens, one direction

> [!question] Problem 2
> Aladdin and Badroulbadour each have a row of positive integers, $A[1\,..\,n]$ and $B[1\,..\,n]$, and a token on square 1. On each turn **both** tokens move in the **same** direction, left or right, each by the number under it at the start of the turn. If either token moves past either end of its row, both players lose. They win if both tokens are on square $n$ at the same time. (With $A = 7, 5, 4, 1, 2, 3, 3, 2, 3, 1, 4, 2$ and $B = 5, 1, 2, 4, 7, 3, 5, 2, 4, 6, 3, 1$ they win with right, left, left, right, right, left, right; with $A = 2, 3, 5, 1, 3$ and $B = 3, 4, 1, 2, 1$ they cannot.) Describe and analyze an algorithm to decide whether they can win.

> [!tip] Recognize it
> **Type:** graph reduction to reachability ([[0-toolkit/02-proof-templates#22-solving-a-problem-by-graph-reduction|template]]). "A game state you can move between" is a vertex; here the state is the *pair* of positions. Moves can go back and forth, so the graph has cycles: search it, do not write a recurrence. Same idea: [[3-homework-and-exams/lab-09a|Lab 9a]] (a number maze).

> [!key]- Answer
> - **The vertices.** All pairs $(i, j)$ with $1\le i, j\le n$: Aladdin's token on square $i$, Badroulbadour's on square $j$. $n^2$ vertices.
> - **The edges** (directed). From $(i, j)$ to $(i + A[i],\ j + B[j])$ if both coordinates are at most $n$ (move right), and to $(i - A[i],\ j - B[j])$ if both are at least 1 (move left). At most $2n^2$ edges, each computed in $O(1)$ time.
> - **The problem.** Is $(n, n)$ reachable from $(1, 1)$? A legal sequence of moves is exactly a path in this graph, since a move that would take either token off its row has no edge.
> - **The algorithm.** Whatever-first search (breadth- or depth-first) from $(1, 1)$.
> - **The time.** $O(V + E) = $ **$O(n^2)$**.

> [!trap] Where the points go
> - A recurrence "$\textsf{Win}(i, j)$ = can win from $(i, j)$" is circular: from $(i, j)$ the tokens can move left and later right again. Without a dag there is no evaluation order.
> - The two tokens move in the **same** direction; a graph with four moves per vertex solves a different game.
> - Write the vertex set as explicit pairs and the time in terms of $n$.

> [!exam] How this is graded
> Graph-reduction rubric ([[0-toolkit/06-how-exams-are-graded#13-graph-reductions|§13]]): the vertices, the edges, the problem (reachability) and how it answers the question, the algorithm, and $O(n^2)$.

## Problem 3 — NP-hardness: choose one

> [!question] Problem 3
> Prove **one** of these NP-hard (and say which).
>
> **(a)** A set $S$ of vertices of an undirected graph is **mostly independent** if more than half the vertices of $S$ have no neighbors in $S$. Given $G$ and $k$, decide whether $G$ has a mostly independent set of size at least $k$.
>
> **(b)** Given an undirected graph $G$ and an integer $k$, decide whether $G$ contains two disjoint independent sets of size $k$.

> [!tip] Recognize it
> Both are independent set in disguise, so **reduce from $\textsf{IndependentSet}$** ([[concepts/independent-set]], [[0-toolkit/02-proof-templates#23-proving-a-problem-np-hard|template]]). The work is a gadget that makes the extra freedom harmless. In (a), a mostly independent set may be half "filler"; supply filler that can never count as independent — a clique. In (b), a second independent set must come from somewhere; supply one that cannot mix with $G$ — new vertices joined to all of $G$.

> [!key]- Answer (a): from independent set, with a clique of fillers
> **The reduction.** Given $G = (V, E)$ and $k\ge 1$ (for $k\le 0$ output a fixed yes-instance), build $G'$: $G$ plus a clique $K$ on $k - 1$ new vertices, with no edges between $K$ and $G$. Output $(G', 2k - 1)$. This takes $O(V + E + k^2)$ time, polynomial because we may assume $k\le V$ (for $k > V$ output a fixed no-instance).
>
> **$G$ has an independent set $I$ of size $k$ ⟹ $G'$ has a mostly independent set of size $2k - 1$.** Let $S = I\cup K$. The $k$ vertices of $I$ have no neighbors in $S$ ($I$ is independent and $K$ is a separate component), and $k > \tfrac{2k-1}{2}$.
>
> **$G'$ has a mostly independent set $S$ with $\lvert S\rvert\ge 2k-1$ ⟹ $G$ has an independent set of size $k$.** Let $F\subseteq S$ be the vertices of $S$ with no neighbors in $S$; then $\lvert F\rvert > \lvert S\rvert/2\ge k - \tfrac12$, so $\lvert F\rvert\ge k$, and $F$ is independent.
> - If $F$ contains no vertex of $K$, then $F\subseteq V$ is an independent set of $G$ of size at least $k$.
> - Otherwise $F$ contains some $c\in K$. Two vertices of $K$ in $S$ would be neighbors, so $c$ is the only vertex of $K$ in $S$, and $F' = F - \{c\}\subseteq V$ is independent with $\lvert F'\rvert\ge k - 1$. If $\lvert F'\rvert\ge k$ we are done. If not, $S\cap V$ has at least $2k - 2 > k - 1 = \lvert F'\rvert$ vertices (when $k\ge 2$), so it contains a vertex $d\notin F'$. No vertex of $F'$ has a neighbor in $S$, so $d$ is not adjacent to $F'$, and $F'\cup\{d\}$ is an independent set of $G$ of size $k$.
>
> The reduction runs in polynomial time, so the problem is NP-hard. $\blacksquare$

> [!key]- Answer (b): from independent set, by a join
> **The reduction.** Given $G = (V, E)$ and $k$: if $k > \lvert V\rvert$, output a fixed no-instance (two disjoint independent sets of size $k$ would need more vertices than $G'$ below has anyway, but this keeps the output polynomial when $k$ is huge). Otherwise build $G'$: $G$ plus a set $X$ of $k$ new vertices, no edges inside $X$, and an edge from every vertex of $X$ to every vertex of $V$. Output $(G', k)$. Time $O(V + E + kV)$.
>
> **$G$ has an independent set $I$ of size $k$ ⟹ yes.** $I$ and $X$ are disjoint independent sets of size $k$ in $G'$.
>
> **$G'$ has disjoint independent sets $I_1, I_2$ of size $k$ ⟹ $G$ has an independent set of size $k$.** Every vertex of $X$ is adjacent to every vertex of $V$, so an independent set of $G'$ lies entirely in $V$ or entirely in $X$. They cannot both lie in $X$: they are disjoint and $\lvert X\rvert = k$. So one of them lies in $V$, and it is an independent set of $G$ of size $k$.
>
> The reduction runs in polynomial time, so the problem is NP-hard. $\blacksquare$

> [!trap] Where the points go
> - (b) with two disjoint copies of $G$ fails: an independent set of size $k$ in two copies may have only $k/2$ vertices in each, so the "if" direction breaks. Test a reduction on a small graph before writing it up.
> - (a) without a gadget fails the same way: a mostly independent set of size $k$ needs only about $k/2$ independent vertices.
> - The "if" direction starts from an **arbitrary** solution of the built instance — here one that may use filler vertices in the worst possible way.

> [!exam] How this is graded
> NP-hardness rubric ([[0-toolkit/06-how-exams-are-graded#14-np-hardness|§14]]): the problem reduced from, a structurally sound and correct reduction, each direction, "polynomial time". Say which part you chose.

## Problem 4 — Palindromic subsequences

> [!question] Problem 4
> **(a)** Find the length of the longest subsequence of a given string $A[1\,..\,n]$ that is a palindrome.
>
> **(b)** A **double palindrome** is the concatenation of two non-empty palindromes, like $\mathtt{REFER}\bullet\mathtt{EE}$. Find the length of the longest subsequence of $A[1\,..\,n]$ that is a double palindrome. (Hint: use part (a).)
>
> For $\mathtt{MAYBEDYNAMICPROGRAMMING}$ the answers are 7 (for example $\mathtt{NMRORMN}$ or $\mathtt{MAYBYAM}$) and 12 (for example $\mathtt{MAYBYAMIRORI}$).

> [!tip] Recognize it
> **Type:** interval dynamic programming. A palindrome is checked from both ends, so the subproblem is a substring $A[i\,..\,j]$, and the backtracking question is "are $A[i]$ and $A[j]$ both used, as the two ends?". (b) asks for one split point: everything before it forms one palindrome, everything after it the other. Template: [[0-toolkit/02-proof-templates#20-writing-up-a-dynamic-program|dynamic program]]; done in class as [[3-homework-and-exams/lab-07b|Lab 7b]] and [[3-homework-and-exams/hw7-dynamic-programming|HW7]].

> [!key]- Answer (a)
> **Function.** $\textsf{LPS}(i, j)$ = the length of the longest palindromic subsequence of $A[i\,..\,j]$, for $1\le i\le n+1$ and $0\le j\le n$; we need $\textsf{LPS}(1, n)$.
>
> **Recurrence.**
> $$
> \textsf{LPS}(i, j) = \begin{cases} 0 & \text{if } i > j\\ 1 & \text{if } i = j\\ \max\{\textsf{LPS}(i+1, j),\ \textsf{LPS}(i, j-1),\ 2 + \textsf{LPS}(i+1, j-1)\} & \text{if } i < j \text{ and } A[i] = A[j]\\ \max\{\textsf{LPS}(i+1, j),\ \textsf{LPS}(i, j-1)\} & \text{if } i < j \text{ and } A[i]\ne A[j].\end{cases}
> $$
> Either $A[i]$ is not used, or $A[j]$ is not used, or both are used — and then they are the two ends and must be equal.
>
> **Memoization and order.** An array $\textsf{LPS}[1\,..\,n+1, 0\,..\,n]$, filled with $i$ from $n+1$ down to 1 and, for each $i$, $j$ from 0 up to $n$.
>
> **Time.** $O(n^2)$ entries, $O(1)$ each: **$O(n^2)$**.

> [!key]- Answer (b)
> A double-palindromic subsequence $P_1\bullet P_2$ uses positions that all lie before those of $P_2$, so for some split $k$ with $1\le k < n$, $P_1$ is a palindromic subsequence of $A[1\,..\,k]$ and $P_2$ one of $A[k+1\,..\,n]$. Conversely, any two such palindromes concatenate to a double-palindromic subsequence. So the answer is
> $$
> \max_{1\le k\le n-1}\big(\textsf{LPS}(1, k) + \textsf{LPS}(k+1, n)\big),
> $$
> read from the table of part (a) (both terms are at least 1, so both palindromes are non-empty; for $n < 2$ there is no double palindrome). **Time:** $O(n^2)$ for the table plus $O(n)$ for the maximum, **$O(n^2)$**.

> [!trap] Where the points go
> - A subsequence is not a substring: the recurrence may skip characters, and the "longest palindromic substring" algorithm answers a different question.
> - In (b), do not run (a) from scratch for every split ($O(n^3)$, still correct but slower): one table of $\textsf{LPS}(i, j)$ for all $i, j$ already contains every prefix and suffix.

> [!exam] How this is graded
> Dynamic-programming rubric ([[0-toolkit/06-how-exams-are-graded#12-dynamic-programming|§12]]) for (a); for (b), the formula, why the split covers every double palindrome, and the time.

## Problem 5 — The largest complete internal subtree

> [!question] Problem 5
> A binary tree is **complete** if every internal node has two children and every leaf has the same depth. An **internal subtree** of a binary tree $T$ is any connected subgraph of $T$. Describe and analyze a recursive algorithm to compute the largest complete internal subtree of a given binary tree; return its root and its depth.

> [!tip] Recognize it
> **Type:** recursion on a tree with one value per vertex ([[concepts/dynamic-programming-on-trees]]). A connected subgraph has a topmost vertex, its root; so compute, for every vertex $v$, the deepest complete subtree **rooted at $v$**, and take the best over all $v$.

> [!key]- Answer
> **Fact.** A complete subtree of depth $d\ge 1$ rooted at $v$ is $v$ together with complete subtrees of depth $d - 1$ rooted at both of $v$'s children; and a complete subtree of depth $d$ contains one of every smaller depth with the same root (cut off the bottom levels). So, writing $\textsf{depth}(v)$ for the largest depth of a complete subtree rooted at $v$,
> $$
> \textsf{depth}(v) = \begin{cases} 1 + \min\{\textsf{depth}(\textit{left}(v)),\ \textsf{depth}(\textit{right}(v))\} & \text{if } v \text{ has two children}\\ 0 & \text{otherwise (just } v\text{).}\end{cases}
> $$
>
> ```text
> Best(v):    〈〈returns (depth(v), the largest depth in v's subtree, a root achieving it)〉〉
>   if v has two children
>     (dL, bL, rL) ← Best(left(v));  (dR, bR, rR) ← Best(right(v))
>     d ← 1 + min(dL, dR)
>   else
>     d ← 0;  (bL, rL) ← (−1, none);  (bR, rR) ← (−1, none)
>     for each child c of v:  (·, bL, rL) ← Best(c)
>   (b, r) ← (d, v)
>   if bL > b then (b, r) ← (bL, rL)
>   if bR > b then (b, r) ← (bR, rR)
>   return (d, b, r)
> ```
>
> Call $\textsf{Best}(\text{root})$ and return its last two values. **Time:** $O(1)$ per vertex besides the recursive calls, so **$O(n)$**.

> [!trap] Where the points go
> - "Internal subtree" is any connected piece, not "a vertex and all its descendants": the complete subtree may stop above the real leaves. That is why the recurrence takes the *minimum* of the children.
> - The best root need not be the root of $T$; keep the maximum over all vertices.

> [!exam] How this is graded
> Recursive-algorithm rubric ([[0-toolkit/06-how-exams-are-graded#11-recursive-algorithms|§11]]): what the function returns in terms of its argument, base case, recursive case, running time.

## Problem 6 — True or false: algorithms and a reduction

> [!question] Problem 6
> Assume P ≠ NP; if there is any other ambiguity, check "No".
>
> **(a)** (1) The solution to $T(n) = 4T(n/4) + O(n)$ is $T(n) = O(n\log n)$. (2) The solution to $T(n) = 4T(n/4) + O(n^2)$ is $T(n) = O(n^2\log n)$. (3) Every directed acyclic graph contains at most one source and at most one sink. (4) Depth-first search explores every path from the source vertex $s$ to every other vertex. (5) For an integer array $A[1\,..\,n]$ let $\textsf{Huh}(i, j) = 0$ if $i < 0$ or $j > n$, and otherwise $\textsf{Huh}(i, j) = \max\{\textsf{Huh}(i, j+1),\ \textsf{Huh}(i-1, j),\ A[i]\cdot A[j] + \textsf{Huh}(i-1, j+1)\}$. We can compute $\textsf{Huh}(n, 0)$ by memoizing into $\textsf{Huh}[0\,..\,n, 0\,..\,n]$ in $O(n^2)$ time, increasing $i$ in the outer loop and increasing $j$ in the inner loop.
>
> **(b)** To prove $\textsf{Duck} := \{\langle M\rangle \mid M \text{ accepts } \mathtt{GRAPES} \text{ but rejects } \mathtt{LEMONADE}\}$ undecidable, Professor Canard claims that if $\textsf{LooksLikeADuck}$ decides $\textsf{Duck}$, then this decides $\textsf{Halt}$: on input $\langle M, w\rangle$, write code for $\textsf{WaddleAway}(x)$ = "run $M$ on $w$ and ignore its output; if $x = \mathtt{LEMONADE}$ return $\textsf{False}$, else return $\textsf{True}$", and return $\textsf{LooksLikeADuck}(\langle\textsf{WaddleAway}\rangle)$. Which must be true for all $\langle M, w\rangle$? (1) If $M$ accepts $w$, then $\textsf{WaddleAway}$ accepts $\mathtt{GRAPES}$. (2) If $M$ diverges on $w$, then $\textsf{WaddleAway}$ rejects $\mathtt{GRAPES}$. (3) If $M$ accepts $w$, then $\textsf{LooksLikeADuck}$ accepts $\langle\textsf{WaddleAway}\rangle$. (4) If $M$ diverges on $w$, then $\textsf{DecideHalt}$ rejects $\langle M, w\rangle$. (5) $\textsf{DecideHalt}$ decides $\textsf{Halt}$.

> [!tip] Recognize it
> Recurrences by level sums ([[concepts/recursion-trees]]); graph facts from [[2-algorithms/06-depth-first-search|Chapter 6]]; for the memoization item, list the three entries $\textsf{Huh}(i, j)$ reads and check that each is written before it in the stated order; for the reduction, the halt/hang table ([[concepts/undecidability-reductions]]).

> [!key]- Answers (a)
> 1. **Yes.** Each level of the recursion tree sums to $n$ ($4\cdot\tfrac n4$) and there are $\log_4 n$ levels.
> 2. **No.** The level sums decrease ($4/4^2 = \tfrac14$), so the solution is $\Theta(n^2)$, not $n^2\log n$. This is the Fall 2025 instructor's answer to this exact item, for this reason ([[5-lecture-log/fa25/2025-12-09|Fall 2025 review day]]). Strictly, $O(n^2\log n)$ is still an upper bound; but the statement says *the solution is*, and the instructions say to check "No" when in doubt.
> 3. **No.** Two isolated vertices form a dag with two sources (and two sinks).
> 4. **No.** Depth-first search visits each vertex once and follows one path to it; a graph can have exponentially many paths.
> 5. **No.** $\textsf{Huh}(i, j)$ reads $\textsf{Huh}(i, j+1)$, which increasing $j$ has not written yet. (Increasing $i$ with **decreasing** $j$ works.)

> [!key]- Answers (b)
> The table: if $M$ halts on $w$ (accepting or rejecting), $\textsf{WaddleAway}$ rejects $\mathtt{LEMONADE}$ and accepts every other string, so it is in $\textsf{Duck}$. If $M$ diverges, $\textsf{WaddleAway}$ hangs on every input, so it accepts nothing and is not in $\textsf{Duck}$.
> 1. **Yes.** $M$ halts, then $\textsf{WaddleAway}$ returns $\textsf{True}$ for $\mathtt{GRAPES}$.
> 2. **No.** It hangs on $\mathtt{GRAPES}$; hanging is not rejecting.
> 3. **Yes.** It accepts $\mathtt{GRAPES}$ and rejects $\mathtt{LEMONADE}$, so it is in $\textsf{Duck}$.
> 4. **Yes.** It accepts nothing, so it is not in $\textsf{Duck}$, and the decider rejects.
> 5. **Yes.** By the table, $\textsf{DecideHalt}$ accepts exactly when $M$ halts on $w$, and it always halts because $\textsf{LooksLikeADuck}$ is a decider. The reduction is correct.

> [!trap] Where the points go
> - (a)2: the solution is $\Theta(n^2)$, so the stated $n^2\log n$ counts as wrong: **No**, as the Fall 2025 instructor answered. This page first said yes (a loose upper bound is technically true); the same question arises on [[3-homework-and-exams/final-practice-1#problem-2--true-or-false-algorithms-and-a-reduction|test 1]] 2(a)1.
> - (b)5: not every professor's reduction is wrong. Check it with the table instead of guessing; this one runs $M$ first on **every** input, which is exactly what makes it work.

## Problem 7 — True or false: languages and reductions

> [!question] Problem 7
> Assume P ≠ NP.
>
> **(a)** Which are true for all languages $L\subseteq\{\mathtt{0},\mathtt{1}\}^*$? (1) $L^* = (L^*)^*$. (2) If $L$ is decidable, then $L^*$ is decidable. (3) $L$ is either regular or NP-hard. (4) If $L$ is undecidable, then $L$ has an infinite fooling set. (5) The language $\{\langle M\rangle \mid M \text{ decides } L\}$ is undecidable.
>
> **(b)** Suppose there is a polynomial-time reduction from $A\subseteq\{\mathtt{0},\mathtt{1}\}^*$ to $B\subseteq\{\mathtt{0},\mathtt{1}\}^*$. Which are true? (1) $A\cap B\ne\varnothing$. (2) There is an algorithm to transform any Python program that solves $B$ in polynomial time into a Python program that solves $A$ in polynomial time. (3) If $B$ is NP-hard, then $A$ is NP-hard. (4) If $B$ is decidable, then $A$ is decidable. (5) If a Turing machine $M$ accepts every string in $B$, then $M$ also accepts every string in $A$.

> [!tip] Recognize it
> **(a)** Language classes and closure: [[0-toolkit/03-the-big-picture|the big picture]]. **(b)** A reduction $f$ transforms *inputs*: $x\in A\iff f(x)\in B$. It carries easiness from $B$ to $A$ (solve $A$ by computing $f$, then solving $B$) and hardness from $A$ to $B$ — never the other way ([[concepts/polynomial-time-reductions]]).

> [!key]- Answers (a)
> 1. **Yes.** Concatenations of strings of $L^*$ are strings of $L^*$, so starring again adds nothing.
> 2. **Yes.** To decide $w\in L^*$, try every way to cut $w$ into non-empty pieces (or run a prefix dynamic program), asking the decider for $L$ about each piece; $\varepsilon\in L^*$ always.
> 3. **No.** $\{\mathtt{0}^n\mathtt{1}^n \mid n\ge 0\}$ is not regular, and it is in P, so it is not NP-hard when P ≠ NP.
> 4. **Yes.** An undecidable language is not regular, and every non-regular language has an infinite fooling set.
> 5. **No.** If $L$ is undecidable, no machine decides it, so this set is $\varnothing$, which is decidable.

> [!key]- Answers (b)
> 1. **No.** $A = \{\mathtt{0}\}$ reduces to $B = \{\mathtt{1}\}$ (send $\mathtt{0}$ to $\mathtt{1}$ and everything else to $\mathtt{0}$), and $A\cap B = \varnothing$.
> 2. **Yes.** Prepend the reduction: compute $f(x)$, then run the program for $B$ on it; polynomial composed with polynomial is polynomial.
> 3. **No.** Hardness goes from $A$ to $B$. $A = \{\mathtt{0}\}$ reduces to the NP-hard $\textsf{3Sat}$ (send $\mathtt{0}$ to a satisfiable formula and everything else to an unsatisfiable one), but $A$ is in P, so it is not NP-hard.
> 4. **Yes.** Compute $f(x)$ and run $B$'s decider.
> 5. **No.** $f$ changes the input: with $A = \{\mathtt{0}\}$, $B = \{\mathtt{1}\}$, a machine that accepts only $\mathtt{1}$ does not accept $\mathtt{0}$.

> [!trap] Where the points go
> - (a)5 against [[3-homework-and-exams/final-practice-1#problem-1--true-or-false-languages-p-np-decidability|test 1, Problem 1(a)3]]: the same escape — when no machine has the property, the set of encodings is empty, hence decidable.
> - (b): a reduction is a transformation of instances, not an inclusion of languages; (1) and (5) both confuse the two.

## Checked against the Fall 2025 walkthrough

> [!success]- The Fall 2025 instructor's answers, problem by problem (spoilers)
> | problem | Fall 2025 instructor ([[5-lecture-log/fa25/2025-12-09\|Dec 9, 2025]]) | this page |
> |---|---|---|
> | 1(a) | fooling set $\{\mathtt0^{2i+1}\}$, suffix $(\mathtt{10})^j$ | $\mathtt0^+$ with an alternating suffix; both correct |
> | 1(b) | even length; two-state DFA; $((\mathtt0+\mathtt1)(\mathtt0+\mathtt1))^*$ | the same |
> | 2 | graph on position pairs, whatever-first search from $(1,1)$, $O(n^2)$ | the same |
> | 3(a) | a clique of $\lvert V\rvert$ fillers, optimization version, a parity case; "it does make me nervous" | a clique of $k-1$ fillers, decision version |
> | 3(b) | two copies of $G$ joined completely; proved for the optimization problem | $G$ joined to $k$ new independent vertices; decision version |
> | 4 | interval dynamic program $\textsf{LPS}(i,j)$, $O(n^2)$; for (b), the best split read from the same table | the same |
> | 5 | depth of the largest complete subtree rooted at each node, in postorder | the same |
> | 6(a) | yes, **no**, no, no, no | the same since Dec 6 (item 2 was yes) |
> | 6(b) | yes, no, yes, yes, yes | the same |
> | 7(a) | yes, yes, no, yes, no | the same |
> | 7(b) | no, yes, no, yes, no | the same |
>
> On 3(b) she reduced to the problem as asked, which is the largest $k$: call the black box on the new graph and return its $k$. She noted that a reduction to the decision version would also be accepted. Writing the answer as asked is the safe choice.

### Sources for this page
Problems from the CS/ECE 374 A (Fall 2026) "Practice Final Exam 2" handout, paraphrased; no official solutions had been posted on Dec 5, so the solutions are ours. Checked by `tools/checks/exams_final.py` (practice final 2 section): the fooling-set suffix of 1(a) for all $i\ne j\le 13$; "even number of odd runs ⟺ even length" on all strings up to length 14, and the DFA and regular expression by exact equivalence; Problem 2's two examples (the winning sequence, and the forced loss) and the search against all move sequences on 250 random puzzles; both NP-hardness reductions against brute force for both problems on every graph with at most 4 vertices and over a hundred random graphs with 5 or 6; both palindrome dynamic programs against all subsequences of 400 random strings, and the handout's 7 and 12 with its example subsequences; the complete-subtree recursion against all connected subgraphs of 200 random trees; the recurrences numerically; both evaluation orders of $\textsf{Huh}$ with a read-before-write guard; Professor Canard's reduction on a model of $M$'s three behaviors; the star decider against all splittings; the reduction from $\{\mathtt{0}\}$ to $\{\mathtt{1}\}$. Compared on Dec 6 with the Fall 2025 instructor's walkthrough of the same test ([[5-lecture-log/fa25/2025-12-09|the review day's two recordings]]); one answer, 6(a)2, changed.
