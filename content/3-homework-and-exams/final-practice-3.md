---
title: "Final exam practice test 3 — solutions"
description: "Seven problems in the final's format, solved: ten true/false items on languages and reductions ('for at least one L'); ten more on recurrences, dags, spanning trees, a recurrence with a cyclic dependency, and Hamiltonian paths in dags; deciding whether a DFA's language is infinite (a cycle among useful states); the best domino tiling of a 2 × n grid; colorful vertex covers (from vertex cover) or rainbow Hamiltonian cycles (from Hamiltonian cycle, by splitting vertices); the longest uphill-then-downhill hike (two longest-path computations in a dag); a DFA and regular expression, and a fooling set for increasing run lengths."
tags: [exam, final, algorithms, np-hardness, undecidability, regular]
---

*Final exam practice test 3 · CS/ECE 374 A, Fall 2026 · seven problems in 180 minutes · the other tests: [[3-homework-and-exams/final-practice-1|test 1]], [[3-homework-and-exams/final-practice-2|test 2]] · the plan and the problem types: [[0-toolkit/10-final-review|final exam review]] · how it is graded: [[0-toolkit/06-how-exams-are-graded|rubrics]]*

> [!note] Where these solutions come from
> No official solutions had been posted when this page was written (Dec 5). The course goes over this test in the final labs, Wed Dec 9, and posts handwritten solutions late that evening; compare with them then. Every algorithm, reduction, automaton and fooling set here is checked against brute force by `tools/checks/exams_final.py`. Each answer is folded: work the problem first.

> [!abstract] In one breath
> **Problems 1–2** are twenty true/false items; this time (a) asks "for **at least one** $L$", so one example suffices, and Kleene star preserves decidability. A DFA's language is infinite exactly when a state that is reachable and can still reach acceptance lies on a cycle (**Problem 3**). **Problem 4** tiles a $2\times n$ grid column by column: one vertical domino, or two horizontal ones covering two columns. **Problem 5**: color $G$ red and add isolated blue vertices; or split every vertex into an "in" and an "out" copy so that every Hamiltonian cycle alternates red and blue. **Problem 6** is two longest-path computations in the uphill dag — from $s$, and from $t$ — added at the summit. **Problem 7** is a three-state DFA with $(\mathtt{1} + \mathtt{01})^*$, and the fooling set $\mathtt{0}^*$ with suffix $\mathtt{1}^j$.

## Problem 1 — True or false: for some language, and reductions

> [!question] Problem 1
> Assume P ≠ NP; if there is any other ambiguity, check "No".
>
> **(a)** Which are true for **at least one** language $L\subseteq\{\mathtt{0},\mathtt{1}\}^*$? (1) $L^* = (L^*)^*$. (2) $L$ is decidable, but $L^*$ is undecidable. (3) $L$ is neither regular nor NP-hard. (4) $L$ is in P, and $L$ has an infinite fooling set. (5) The language $\{\langle M\rangle \mid M \text{ accepts } L\}$ is undecidable.
>
> **(b)** Suppose there is a polynomial-time reduction from a language $A$ to a language $B$ (both over $\{\mathtt{0},\mathtt{1}\}$). Which are always true? (1) $A\subseteq B$. (2) If $B\in\text{P}$, then $A\in\text{P}$. (3) If $B$ is NP-hard, then $A$ is NP-hard. (4) If $B$ is regular, then $A$ is regular. (5) If $B$ is regular, then $A$ is decidable.

> [!tip] Recognize it
> "For at least one $L$" needs one example and a "No" needs a reason it can *never* happen. A reduction carries easiness backward (from $B$ to $A$) and hardness forward (from $A$ to $B$) — and the reduction itself is a polynomial-time algorithm, far more than a finite automaton can compute ([[concepts/polynomial-time-reductions]]).

> [!key]- Answers (a)
> 1. **Yes.** It holds for every $L$, for instance $L = \varnothing$.
> 2. **No.** Decidable languages are closed under Kleene star: try every way to cut $w$ into non-empty pieces and ask $L$'s decider about each.
> 3. **Yes.** $\{\mathtt{0}^n\mathtt{1}^n \mid n\ge 0\}$: not regular, in P, so not NP-hard when P ≠ NP.
> 4. **Yes.** The same $\{\mathtt{0}^n\mathtt{1}^n\}$: in P, and not regular, so it has an infinite fooling set ($\mathtt{0}^*$).
> 5. **Yes.** $L = \varnothing$: $\{\langle M\rangle \mid \textsf{Accept}(M) = \varnothing\}$ is undecidable by Rice's theorem.

> [!key]- Answers (b)
> 1. **No.** $A = \{\mathtt{0}\}$ reduces to $B = \{\mathtt{1}\}$ (send $\mathtt{0}$ to $\mathtt{1}$, everything else to $\mathtt{0}$).
> 2. **Yes.** Compute the reduction, then run $B$'s polynomial-time algorithm.
> 3. **No.** $\{\mathtt{0}\}\in\text{P}$ reduces to the NP-hard $\textsf{3Sat}$ and is not NP-hard.
> 4. **No.** $\{\mathtt{0}^n\mathtt{1}^n\}$ is in P, so it reduces to $\{\mathtt{1}\}$ (decide it, output $\mathtt{1}$ or $\mathtt{0}$), but it is not regular.
> 5. **Yes.** A regular language is decidable, so compute the reduction and run $B$'s decider.

> [!trap] Where the points go
> - (a)5 against [[3-homework-and-exams/final-practice-1#problem-1--true-or-false-languages-p-np-decidability|test 1, Problem 1(a)3]] ("for every $L$"): there a non-acceptable $L$ makes the set empty; here one acceptable $L$ suffices for Rice.
> - (b)4 versus (b)5: a polynomial-time reduction can hide all the work of deciding $A$, so it preserves "decidable" and "in P", never "regular".

## Problem 2 — True or false: algorithms and two graph languages

> [!question] Problem 2
> Assume P ≠ NP; if there is any other ambiguity, check "No".
>
> **(a)** (1) The solution to $T(n) = 8T(n/2) + O(n^2)$ is $T(n) = O(n^2)$. (2) The solution to $T(n) = 2T(n/8) + O(n^2)$ is $T(n) = O(n^2)$. (3) Every directed acyclic graph contains at least one sink. (4) Given any undirected graph $G$, we can compute a spanning tree of $G$ in $O(V+E)$ time using whatever-first search. (5) For an integer array $A[1\,..\,n]$ let $\textsf{What}(i, j) = 0$ if $i<0$ or $i>n$ or $j<0$ or $j>n$, and otherwise $\textsf{What}(i, j) = \max\{\textsf{What}(i, j-1),\ \textsf{What}(i-1, j),\ A[i]\cdot A[j] + \textsf{What}(i+1, j+1)\}$. We can memoize this into $\textsf{What}[0\,..\,n, 0\,..\,n]$ in $O(n^2)$ time, increasing $i$ in the outer loop and increasing $j$ in the inner loop.
>
> **(b)** $\textsf{DirHamPath}$ is the set of directed graphs with a Hamiltonian path, $\textsf{Acyclic}$ the set of directed acyclic graphs (adjacency matrices). (1) $\textsf{Acyclic}\in\text{NP}$. (2) $\textsf{Acyclic}\cap\textsf{DirHamPath}\in\text{P}$. (3) $\textsf{DirHamPath}$ is decidable. (4) A polynomial-time reduction from $\textsf{DirHamPath}$ to $\textsf{Acyclic}$ would imply P = NP. (5) A polynomial-time reduction from $\textsf{Acyclic}$ to $\textsf{DirHamPath}$ would imply P = NP.

> [!tip] Recognize it
> Level sums for the recurrences ([[concepts/recursion-trees]]); "any graph" invites the disconnected case; draw the dependency arrows of $\textsf{What}$. In (b), $\textsf{Acyclic}$ is easy (topological sort), $\textsf{DirHamPath}$ is NP-hard, and in a dag a Hamiltonian path has nowhere to go but along the topological order ([[concepts/topological-sort]]).

> [!key]- Answers (a)
> 1. **No.** Level sums grow by $8/2^2 = 2$: the leaves dominate and $T(n) = \Theta(n^3)$.
> 2. **Yes.** Level sums shrink by $2/8^2 = \tfrac1{32}$: the root dominates.
> 3. **Yes.** Start anywhere and follow outgoing edges; with no cycles and finitely many vertices the walk must stop, at a sink. (Graphs have at least one vertex.)
> 4. **No.** A disconnected graph has no spanning tree; whatever-first search gives a spanning tree of each component, a spanning forest.
> 5. **No.** $\textsf{What}(i, j)$ reads $\textsf{What}(i+1, j+1)$, not yet written when $i$ increases; in fact $(i, j)\to(i+1, j+1)\to(i+1, j)\to(i, j)$ is a cycle of calls, so no evaluation order exists.

> [!key]- Answers (b)
> 1. **Yes.** $\textsf{Acyclic}\in\text{P}\subseteq\text{NP}$ (depth-first search or topological sort).
> 2. **Yes.** A dag has a Hamiltonian path exactly when consecutive vertices of its topological order are joined by edges (the path must visit them in that order), which takes polynomial time to check.
> 3. **Yes.** Try all $n!$ vertex orders.
> 4. **Yes.** $\textsf{DirHamPath}$ is NP-hard and $\textsf{Acyclic}\in\text{P}$; the reduction would solve an NP-hard problem in polynomial time.
> 5. **No.** $\textsf{Acyclic}\in\text{P}$, so such a reduction exists anyway (decide, then output a fixed yes- or no-instance), and P ≠ NP is consistent with it.

> [!trap] Where the points go
> - (a)4: the trap is "any". Whatever-first search is the right tool and the right time, but the object does not exist for every graph.
> - (a)5: "increasing $i$ and $j$" fails, but so does every other order; say why (the cycle), not only that this order fails.

## Problem 3 — Is a DFA's language infinite?

> [!question] Problem 3
> Describe and analyze an algorithm to determine whether the language accepted by a given DFA (input alphabet $\{\mathtt{0},\mathtt{1}\}$) is finite or infinite. Hint: DFAs are directed graphs.

> [!tip] Recognize it
> **Type:** a graph algorithm about an automaton — the two halves of the course meet. **Approach:** a string is accepted along a walk from the start to an accepting state; infinitely many accepted strings need a loop somewhere on such a walk. So: find the states that are both reachable and **useful** (can still reach an accepting state), and look for a cycle among them ([[concepts/depth-first-search]], [[concepts/dfa]]).

> [!key]- Answer
> Let the DFA be $M = (Q, \{\mathtt{0}, \mathtt{1}\}, \delta, s, A)$, viewed as a directed graph with an edge $q\to\delta(q, a)$ for each state $q$ and symbol $a$.
> 1. $R$ = the states reachable from $s$: whatever-first search from $s$.
> 2. $C$ = the states from which some accepting state is reachable: whatever-first search from all of $A$ in the reversed graph.
> 3. Answer **infinite** if the subgraph induced on $R\cap C$ has a directed cycle (a self-loop counts), **finite** otherwise: depth-first search for a back edge, or try to topologically sort it.
>
> **Correct.** If a state $q\in R\cap C$ lies on a cycle, write $x$ for a string leading from $s$ to $q$, $y\ne\varepsilon$ for the cycle's label from $q$ back to $q$, and $z$ for a string from $q$ to an accepting state: then $xy^iz$ is accepted for every $i\ge 0$, infinitely many strings. Conversely, if $L(M)$ is infinite it contains a string of length at least $\lvert Q\rvert$; its accepting run visits $\lvert Q\rvert + 1$ states, all in $R\cap C$ (each is reached from $s$ and leads to acceptance), so some state repeats, and the part of the run between the repeats is a cycle inside $R\cap C$.
>
> **Time.** The graph has $\lvert Q\rvert$ vertices and $2\lvert Q\rvert$ edges; three searches take **$O(\lvert Q\rvert)$** time.

> [!trap] Where the points go
> - "Infinite iff the graph has a cycle" is wrong: almost every DFA has a cycle — the dead state's self-loop, for one. The cycle must be reachable **and** able to reach acceptance.
> - Do not enumerate strings: "try all strings up to some length" without the length bound and its proof is not an algorithm, and with it is exponential.

> [!exam] How this is graded
> Graph-reduction rubric ([[0-toolkit/06-how-exams-are-graded#13-graph-reductions|§13]]): the graph (the DFA's states and transitions), what is computed on it and why it answers the question, the black-box algorithms, the time.

## Problem 4 — The best domino tiling

> [!question] Problem 4
> Tile a $2\times n$ grid with dominos ($1\times 2$ rectangles), each covering two squares horizontally or vertically, every square covered once. Each square has a point value (positive, negative or zero). The **value** of a tiling is the sum of the points under vertical dominos **minus** the sum of the points under horizontal dominos. Compute the largest possible value, given $\textit{Points}[1\,..\,2, 1\,..\,n]$. For the handout's grid (rows $5, 2, -3, 2, -7, 3$ and $1, -6, 0, -1, 4, -2$) the answer is 16.

> [!tip] Recognize it
> **Type:** one-dimensional dynamic programming over a sequence. **The backtracking question:** how is the first column covered? Either by one vertical domino, or by two horizontal dominos that also cover the second column (a horizontal domino in one row forces one in the other row, or the leftover square cannot be covered). Same shape as [[2-algorithms/03-dynamic-programming|Fibonacci-type recurrences]].

> [!key]- Answer
> Write $c_i = \textit{Points}[1, i] + \textit{Points}[2, i]$ for the column sums.
>
> **Function.** $\textsf{Best}(i)$ = the largest value of a tiling of columns $i$ through $n$, for $1\le i\le n+1$; we need $\textsf{Best}(1)$.
>
> **Recurrence.**
> $$
> \textsf{Best}(i) = \begin{cases} 0 & \text{if } i = n+1\\ c_n & \text{if } i = n\\ \max\big\{c_i + \textsf{Best}(i+1),\ -(c_i + c_{i+1}) + \textsf{Best}(i+2)\big\} & \text{if } i\le n-1.\end{cases}
> $$
> **Memoization and order.** An array $\textsf{Best}[1\,..\,n+1]$, filled from $n+1$ down to 1.
>
> **Time.** $O(n)$ entries, $O(1)$ each: **$O(n)$**.
>
> On the example the column sums are $6, -4, -3, 1, -3, 1$ and the table, from $i = 7$ down to 1, is $0, 1, 2, 3, 4, 10, 16$: a vertical domino in column 1, horizontal pairs on columns 2–3 and 4–5, a vertical domino in column 6, for $6 + 7 + 2 + 1 = 16$.

> [!trap] Where the points go
> - Horizontal dominos come in stacked pairs. Allowing a single horizontal domino in one row (and something else in the other) describes shapes that cannot be completed.
> - The value subtracts horizontal squares: get the sign right in the recurrence.

> [!exam] How this is graded
> Dynamic-programming rubric ([[0-toolkit/06-how-exams-are-graded#12-dynamic-programming|§12]]): the function in English with its parameter and the final call, the recurrence with its base cases, the array, the order and the time.

## Problem 5 — NP-hardness: choose one

> [!question] Problem 5
> Prove **one** of these NP-hard (and say which).
>
> **(a)** In an undirected graph whose vertices are colored red or blue, a **colorful vertex cover** is a vertex cover of even size with exactly half its vertices red and half blue. Given $G$ and an even integer $k$, decide whether $G$ has a colorful vertex cover of size at most $k$.
>
> **(b)** In a directed graph with colored edges, a **rainbow Hamiltonian cycle** is a cycle through every vertex exactly once in which no two consecutive edges have the same color. Decide whether $G$ has a rainbow Hamiltonian cycle.

> [!tip] Recognize it
> (a) is vertex cover with a side condition: **reduce from $\textsf{VertexCover}$** and make the side condition free to satisfy (add blue vertices that cover nothing but can always be added). (b) is Hamiltonian cycle with a side condition: **reduce from directed $\textsf{HamCycle}$** ([[concepts/hamiltonian-cycle]]) and make every Hamiltonian cycle automatically rainbow. Template: [[0-toolkit/02-proof-templates#23-proving-a-problem-np-hard|NP-hardness]].

> [!key]- Answer (a): from vertex cover
> **The reduction.** Given an undirected graph $G = (V, E)$ with $n$ vertices and an integer $k$ (if $k > n$, replace it by $n$; if $k < 0$, output a fixed no-instance): color every vertex of $G$ red, add $n$ new isolated vertices colored blue, and output this graph $G'$ with the even integer $2k$. Time $O(V + E)$.
>
> **$G$ has a vertex cover $C$ with $\lvert C\rvert\le k$ ⟹ yes.** Add $\lvert C\rvert\le n$ of the blue vertices to $C$. The result still covers every edge of $G'$ (the blue vertices have no edges), has even size $2\lvert C\rvert\le 2k$, and is half red and half blue.
>
> **$G'$ has a colorful vertex cover $S$ with $\lvert S\rvert\le 2k$ ⟹ $G$ has a vertex cover of size at most $k$.** The edges of $G'$ are exactly the edges of $G$, and blue vertices touch none of them, so the red part $S\cap V$ covers every edge of $G$. It has $\lvert S\rvert/2\le k$ vertices.
>
> The reduction runs in polynomial time, so the problem is NP-hard. $\blacksquare$

> [!key]- Answer (b): from directed Hamiltonian cycle
> **The reduction.** Given a directed graph $G = (V, E)$, build $G'$: for each vertex $v$, two vertices $v_{\text{in}}$ and $v_{\text{out}}$ joined by a **red** edge $v_{\text{in}}\to v_{\text{out}}$; for each edge $u\to v$ of $G$, a **blue** edge $u_{\text{out}}\to v_{\text{in}}$. Output $G'$. Time $O(V + E)$.
>
> **The key fact.** In $G'$, the only edge out of $v_{\text{in}}$ is red and the only edge into $v_{\text{out}}$ is red, while every other edge is blue, from an "out" vertex to an "in" vertex. So every cycle alternates red and blue, and is rainbow.
>
> **$G$ has a Hamiltonian cycle $v_1\to v_2\to\cdots\to v_n\to v_1$ ⟹ yes.** $v_{1,\text{in}}\to v_{1,\text{out}}\to v_{2,\text{in}}\to\cdots\to v_{n,\text{out}}\to v_{1,\text{in}}$ is a Hamiltonian cycle of $G'$, rainbow by the key fact.
>
> **$G'$ has a rainbow Hamiltonian cycle ⟹ $G$ has a Hamiltonian cycle.** Every time the cycle enters some $v_{\text{in}}$ it must continue to $v_{\text{out}}$, and then leave along a blue edge $v_{\text{out}}\to w_{\text{in}}$ coming from an edge $v\to w$ of $G$. Reading off the vertices $v$ in the order their pairs appear gives a cycle of $G$ that visits every vertex exactly once.
>
> The reduction runs in polynomial time, so the problem is NP-hard. $\blacksquare$

> [!trap] Where the points go
> - (a): the new instance must satisfy "even" and "half and half" by construction — the blue fillers do both. Coloring $G$'s own vertices half red and half blue does not work: you do not know which vertices the cover uses.
> - (b): coloring the edges of $G$ itself cannot make every Hamiltonian cycle rainbow in general (with two colors, an odd cycle cannot alternate); splitting the vertices is what forces alternation.

> [!exam] How this is graded
> NP-hardness rubric ([[0-toolkit/06-how-exams-are-graded#14-np-hardness|§14]]). Say which part you chose.

## Problem 6 — The longest uphill-then-downhill hike

> [!question] Problem 6
> A mountain is given as an $n\times n$ grid $\textit{Elevation}[1\,..\,n, 1\,..\,n]$. You may hike from a point to its north, south, east or west neighbor if their elevations differ by at most $\Delta$. Find the longest hike from $s$ to $t$ that is an uphill climb (elevation strictly increases at every step) followed by a downhill climb (strictly decreases at every step).

> [!tip] Recognize it
> **Type:** graph reduction to **longest paths in a dag**. "Strictly uphill" means no step can ever be undone: the uphill moves form a dag, ordered by elevation. The hike is an uphill path from $s$ to a summit $p$, then a downhill path from $p$ to $t$ — which is an uphill path from $t$ to $p$ walked backwards. So compute longest uphill paths from $s$ and from $t$ and add them ([[concepts/dynamic-programming-on-dags]], [[3-homework-and-exams/hw9-more-graph-algorithms|HW9]]).

> [!key]- Answer
> - **The graph.** The uphill dag $U$: a vertex for each grid point, and an edge $p\to q$ whenever $q$ is a north/south/east/west neighbor of $p$ with $\textit{Elevation}(p) < \textit{Elevation}(q)\le\textit{Elevation}(p) + \Delta$. Every edge goes strictly up, so $U$ has no cycles; it has $n^2$ vertices and at most $4n^2$ edges.
> - **The problem.** $\textsf{Up}(p)$ = the number of steps of the longest path from $s$ to $p$ in $U$, and $\textsf{Down}(p)$ = the number of steps of the longest path from $t$ to $p$ in $U$ (that is, the longest downhill climb from $p$ to $t$); both are $-\infty$ if there is no such path. The answer is $\max_p\big(\textsf{Up}(p) + \textsf{Down}(p)\big)$, or "no hike" if every sum is $-\infty$.
> - **The algorithm.** Longest paths from one source in a dag: in a topological order of $U$ (for instance by increasing elevation), $\textsf{Up}(s) = 0$ and $\textsf{Up}(q) = 1 + \max\{\textsf{Up}(p) \mid p\to q\}$; the same for $\textsf{Down}$ from $t$.
> - **The time.** A topological sort and two passes over the edges: $O(V + E) =$ **$O(n^2)$** ($O(n^2\log n)$ if you sort by elevation instead).
>
> If both parts must contain at least one step, take the maximum over summits $p\ne s, t$.

> [!trap] Where the points go
> - Longest path is NP-hard in general graphs; it is easy here **because** the graph is a dag. Say so.
> - One search from $s$ cannot both climb and descend; split at the summit.
> - The downhill part ends at $t$, so its longest paths are computed from $t$, in the same uphill dag.

> [!exam] How this is graded
> Graph-reduction rubric ([[0-toolkit/06-how-exams-are-graded#13-graph-reductions|§13]]): the graph, the problem on it (two longest-path computations and the formula that combines them), the algorithm, $O(n^2)$.

## Problem 7 — Runs again: a DFA and a fooling set

> [!question] Problem 7
> **(a)** $L_a$ is the set of strings in $\{\mathtt{0},\mathtt{1}\}^*$ in which every $\mathtt{0}$ is followed immediately by at least one $\mathtt{1}$: it contains $\mathtt{010111}$, $\mathtt{1111}$ and $\varepsilon$, but not $\mathtt{001100}$ or $\mathtt{1111110}$. Describe a DFA or NFA for $L_a$ (mnemonic state names) and give a regular expression.
>
> **(b)** $L_b$ is the set of strings whose run lengths are increasing (every run except the last is followed immediately by a longer run): it contains $\mathtt{0110001111}$, $\mathtt{1100000}$, $\mathtt{000}$ and $\varepsilon$, but not $\mathtt{000111}$ or $\mathtt{100011}$. Prove that $L_b$ is not regular.

> [!tip] Recognize it
> (a) is a local condition: remember only whether a $\mathtt{1}$ is owed ([[0-toolkit/02-proof-templates#5-describing-a-dfa|describing a DFA]]). (b) compares consecutive unbounded lengths: fooling set with the first run as the fooling strings and a second run as the suffix ([[0-toolkit/02-proof-templates#7-fooling-set-proof|template]]).

> [!key]- Answer (a)
> **DFA.** States $\textsf{ok}$ (start, accepting: no $\mathtt{1}$ is owed), $\textsf{owe1}$ (just read a $\mathtt{0}$) and $\textsf{dead}$ (a $\mathtt{0}$ was followed by $\mathtt{0}$).
>
> | state | $\mathtt{0}$ | $\mathtt{1}$ |
> |---|---|---|
> | $\textsf{ok}$ (start, accepting) | $\textsf{owe1}$ | $\textsf{ok}$ |
> | $\textsf{owe1}$ | $\textsf{dead}$ | $\textsf{ok}$ |
> | $\textsf{dead}$ | $\textsf{dead}$ | $\textsf{dead}$ |
>
> **Regular expression.** $(\mathtt{1} + \mathtt{01})^*$: the string is a sequence of blocks, each a lone $\mathtt{1}$ or a $\mathtt{0}$ with the $\mathtt{1}$ it owes.

> [!key]- Answer (b)
> Let $F = \mathtt{0}^* = \{\mathtt{0}^i \mid i\ge 0\}$. For distinct $x = \mathtt{0}^i$ and $y = \mathtt{0}^j$ in $F$, name them so that $i < j$, and let $z = \mathtt{1}^j$.
> - $xz = \mathtt{0}^i\mathtt{1}^j$ has run lengths $i < j$ (or just $j$, if $i = 0$), so $xz\in L_b$.
> - $yz = \mathtt{0}^j\mathtt{1}^j$ has two runs of equal length, so $yz\notin L_b$.
>
> So $F$ is an infinite fooling set for $L_b$, and $L_b$ is not regular. $\blacksquare$

> [!trap] Where the points go
> - (a): "every $\mathtt{0}$ is followed by a $\mathtt{1}$" also forbids a final $\mathtt{0}$, which is why $\textsf{owe1}$ is not accepting.
> - (b): it is fine to name the shorter string $x$ ("without loss of generality $i < j$") because the definition of a fooling set is symmetric in $x$ and $y$.

> [!exam] How this is graded
> (a) DFA and regular-expression rubrics ([[0-toolkit/06-how-exams-are-graded#6-dfas-and-nfas|§6]], [[0-toolkit/06-how-exams-are-graded#5-regular-expressions-and-grammars|§5]]); (b) fooling-set rubric ([[0-toolkit/06-how-exams-are-graded#7-fooling-sets|§7]]).

### Sources for this page
Problems from the CS/ECE 374 A (Fall 2026) "Practice Final Exam 3" handout, paraphrased; no official solutions had been posted on Dec 5, so the solutions are ours. Checked by `tools/checks/exams_final.py` (practice final 3 section): the recurrences numerically; the cycle of calls in $\textsf{What}$; "a dag has a Hamiltonian path iff its topological order is one" on every dag with at most 4 vertices; the finiteness test against a brute-force search for long accepted strings on 500 random DFAs; the domino recurrence against all tilings of 400 random grids, and the example's 16 (and that −6 and 2 are values of tilings); both NP-hardness reductions against brute force for both problems (every graph with at most 4 vertices or every digraph with at most 3, plus random larger ones); the hike against all up-then-down walks on 400 random grids; the DFA and $(\mathtt{1}+\mathtt{01})^*$ against the definition and each other; the fooling-set suffix for all $i<j<15$.
