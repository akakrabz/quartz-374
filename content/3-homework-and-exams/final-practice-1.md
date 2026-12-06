---
title: "Final exam practice test 1 — solutions"
description: "Seven problems in the final's format, solved: ten true/false items on languages, P, NP and decidability; ten more on recurrences, forests, Bellman–Ford, a cyclic recurrence and a broken undecidability reduction; counting the AVL-balanced vertices of a full binary tree; Hamiltonian bicycles (from Hamiltonian cycle) or a partition into three cliques (from 3-coloring); shortest walks that never repeat a color, on vertices and on edges; Vankin's Mile and its palindromic variant; a mod-3 DFA and a fooling set."
tags: [exam, final, algorithms, np-hardness, undecidability, regular]
---

*Final exam practice test 1 · CS/ECE 374 A, Fall 2026 · seven problems in 180 minutes · the other tests: [[3-homework-and-exams/final-practice-2|test 2]], [[3-homework-and-exams/final-practice-3|test 3]] · the plan and the problem types: [[0-toolkit/10-final-review|final exam review]] · how it is graded: [[0-toolkit/06-how-exams-are-graded|rubrics]]*

> [!note] Where these solutions come from
> No official solutions had been posted when this page was written (Dec 5). The course goes over this test at the optional review party on Mon Dec 7 (6–8 pm) and posts handwritten solutions late that evening; compare with them then. Every algorithm, reduction, automaton and fooling set here is checked against brute force by `tools/checks/exams_final.py`. Each answer is folded: work the problem first.

> [!abstract] In one breath
> **Problems 1–2** are twenty true/false items: "for every $L$" fails with one bad $L$; a regular language is in P; $\textsf{Tree}$ is easy, so it is not NP-hard but anything reduces to it; $O(\cdot)$ is only an upper bound; a recurrence whose calls go both ways cannot be memoized; and a reduction that makes the new machine *reject* the required strings decides nothing. **Problem 3** counts AVL-balanced vertices with one post-order pass that returns two numbers per vertex. **Problem 4**: a Hamiltonian bicycle in two disjoint copies of $G$ is a Hamiltonian cycle of $G$ in each copy; or, a 3-coloring of $G$ is a partition of the complement into three cliques. **Problem 5** deletes same-colored edges and runs Dijkstra, then for edge colors remembers the last color in the vertex. **Problem 6** is a right/down grid DP, then a four-index "two ends moving inward" DP for palindromes. **Problem 7** is a three-state DFA for a sum mod 3 and the fooling set $\mathtt{0}^*$ with suffix $\mathtt{1}^j\mathtt{2}^{i+j+1}$.

## Problem 1 — True or false: languages, P, NP, decidability

> [!question] Problem 1
> Check "Yes" if the statement is always true and "No" otherwise, with a brief explanation. Assume P ≠ NP; if there is any other ambiguity, check "No".
>
> **(a)** Which statements are true for every language $L\subseteq\{\mathtt{0},\mathtt{1}\}^*$? (1) $(L^*)^*$ is infinite. (2) If $L$ is decidable then its complement $\overline{L}$ is undecidable. (3) $\{\langle M\rangle \mid M \text{ accepts } L\}$ is undecidable. (4) Either $L$ is finite or $L$ is NP-hard. (5) Either $L$ has an infinite fooling set or $L\in\text{P}$.
>
> **(b)** $\textsf{Tree}$ is the set of connected undirected graphs with no cycles; $\textsf{HamPath}$ the set of undirected graphs with a Hamiltonian path (both given as adjacency matrices). Which are true, assuming P ≠ NP? (1) $\textsf{Tree}$ is NP-hard. (2) $\textsf{Tree}\cap\textsf{HamPath}$ is NP-hard. (3) $\textsf{Tree}\cup\textsf{HamPath}$ is NP-hard. (4) $\textsf{HamPath}$ is undecidable. (5) A reduction from $\textsf{Tree}$ to $\textsf{HamPath}$ would imply P = NP.

> [!tip] Recognize it
> **Type:** true/false, one sentence each. **Approach:** for "true for every $L$", hunt for one counterexample among $\varnothing$, $\{\varepsilon\}$, $\mathtt{0}^*$, $\{\mathtt{0}^n\mathtt{1}^n\}$ and a non-acceptable language; for a statement about a problem in P, remember that an easy problem reduces to *everything* nontrivial and is NP-hard only if P = NP. The facts behind every item: [[0-toolkit/03-the-big-picture|the big picture]], [[concepts/np-hardness]], [[concepts/rices-theorem]].

> [!key]- Answers (a)
> 1. **No.** $L=\varnothing$ gives $L^*=\{\varepsilon\}=(L^*)^*$, which is finite.
> 2. **No.** Decidable languages are closed under complement (swap the decider's answers); $\varnothing$ and its complement are both decidable.
> 3. **No.** If $L$ is not acceptable, no Turing machine accepts $L$, so this set is $\varnothing$, which is decidable. (For an acceptable $L$ it is undecidable by Rice's theorem — "for every $L$" is what fails.)
> 4. **No.** $\mathtt{0}^*$ is infinite and regular, so it is in P, so it is not NP-hard when P ≠ NP.
> 5. **Yes.** A language with no infinite fooling set is regular (Myhill–Nerode), and every regular language is in P.

> [!key]- Answers (b)
> 1. **No.** $\textsf{Tree}\in\text{P}$ (one whatever-first search for connectivity, and count $E = V-1$); an NP-hard language in P would give P = NP.
> 2. **No.** A tree has a Hamiltonian path exactly when it is a path (every degree at most 2), so $\textsf{Tree}\cap\textsf{HamPath}\in\text{P}$.
> 3. **Yes.** $\textsf{HamPath}$ reduces to it: map a tree that is not a path to a fixed graph in neither language (two disjoint triangles) and every other graph to itself.
> 4. **No.** Trying all $n!$ vertex orders decides it.
> 5. **No.** $\textsf{Tree}\in\text{P}$, so such a reduction exists anyway: decide $\textsf{Tree}$ in polynomial time and output a fixed yes- or no-instance of $\textsf{HamPath}$.

> [!trap] Where the points go
> - (a)3: Rice's theorem needs a machine that accepts a language *in* the property. When no machine accepts $L$ at all, the set of encodings is empty. Compare [[3-homework-and-exams/final-practice-3#problem-1--true-or-false-for-some-language-and-reductions|test 3, Problem 1(a)]], which asks "for at least one $L$" — there the answer flips.
> - (b)3 versus (b)2: a union with a hard language can stay hard, an intersection with an easy, very restrictive one usually does not. Justify (b)3 with an actual reduction, not with "it contains $\textsf{HamPath}$" — containing a hard language proves nothing ($\Sigma^*$ contains everything and is trivial).
> - (b)5: the direction of a reduction. A reduction *from* an easy problem says nothing; a reduction *to* an easy problem from an NP-hard one would give P = NP.

## Problem 2 — True or false: algorithms and a reduction

> [!question] Problem 2
> Same instructions.
>
> **(a)** (1) $T(n) = 3T(n/3) + O(n^2)$ implies $T(n) = O(n^2\log n)$. (2) $T(n) = T(n/2) + T(n/3) + T(n/6) + O(n)$ implies $T(n) = O(n)$. (3) There is a forest with 374 vertices and 225 edges. (4) Given any directed graph $G$ with positive edge weights, Bellman–Ford computes shortest paths from $s$ to every vertex in $O(VE)$ time. (5) For an integer array $A[1\,..\,n]$ let $\textsf{Ohio}(i) = 0$ if $i<1$ or $i>n$, and otherwise $\textsf{Ohio}(i) = A[i] + \max\{\textsf{Ohio}(i + A[i]),\ \textsf{Ohio}(i - A[i])\}$. We can compute $\textsf{Ohio}(n)$ by memoizing into a two-dimensional array $\textsf{Ohio}[1\,..\,n]$, filled by increasing $i$, in $O(n)$ time.
>
> **(b)** To prove $\textsf{Chalmers} := \{\langle M\rangle \mid M \text{ accepts both } \mathtt{STEAMED} \text{ and } \mathtt{HAMS}\}$ undecidable, Professor Skinner claims that if $\textsf{SuperNintendo}$ decides $\textsf{Chalmers}$, then this decides $\textsf{Halt}$: on input $\langle M, w\rangle$, encode the machine $\textsf{AuroraBorealis}(x)$ = "if $x$ is $\mathtt{STEAMED}$, $\mathtt{HAMS}$ or $\mathtt{UTICA}$, run $M$ on $w$ and return $\textsf{False}$; otherwise return $\textsf{True}$", and return $\textsf{SuperNintendo}(\langle\textsf{AuroraBorealis}\rangle)$. Which are true for all $\langle M, w\rangle$? (1) If $M$ hangs on $w$, then $\textsf{AuroraBorealis}$ accepts $\mathtt{ALBANY}$. (2) If $M$ accepts $w$, then $\textsf{SuperNintendo}$ accepts $\langle\textsf{AuroraBorealis}\rangle$. (3) If $M$ hangs on $w$, then $\textsf{DecideHalt}$ rejects $\langle M, w\rangle$. (4) $\textsf{DecideHalt}$ decides $\textsf{Halt}$. (5) We could have proved $\textsf{Chalmers}$ undecidable with Rice's theorem instead.

> [!tip] Recognize it
> **Recurrences:** compare consecutive levels of the recursion tree ([[concepts/recursion-trees]]). **A memoization claim:** draw which entries an entry reads; an order exists only if those arrows never go both ways ([[concepts/memoization]]). **A reduction to check:** make the table "what does the built machine do on each input when $M$ halts / when $M$ hangs" — every item follows from it ([[concepts/undecidability-reductions]]).

> [!key]- Answers (a)
> 1. **Yes, read literally, but the key may say No.** The level sums are $n^2, \tfrac13n^2, \tfrac19n^2, \ldots$, a decreasing geometric series, so $T(n) = \Theta(n^2)$, and $O(n^2\log n)$ is a true but loose upper bound. On the matching item of Practice Final 2 (6(a)2, "the solution … is $O(n^2\log n)$") the Fall 2025 instructor answered **No** ([[5-lecture-log/fa25/2025-12-09|review day]]). Here the word is "implies", which reads more literally. Check the official solution after Monday's session; the instructions say to check "No" when in doubt.
> 2. **No.** $\tfrac12 + \tfrac13 + \tfrac16 = 1$, so every level of the recursion tree sums to $n$ for about $\log_6 n$ levels: $T(n) = \Theta(n\log n)$ when the $O(n)$ term is $\Theta(n)$.
> 3. **Yes.** A forest with $V$ vertices and $c$ components has $V - c$ edges; $c = 149$ works, for example a path on 226 vertices plus 148 isolated vertices.
> 4. **Yes.** Bellman–Ford runs in $O(VE)$ time on every graph without negative cycles; positive weights are a special case (Dijkstra is faster, but that does not make the statement false).
> 5. **No.** $\textsf{Ohio}(i)$ reads $\textsf{Ohio}(i + A[i])$, a larger index when $A[i] > 0$, so increasing $i$ reads entries before they are written; worse, the recursion can be cyclic ($A = [1, 1]$: $\textsf{Ohio}(1)$ calls $\textsf{Ohio}(2)$, which calls $\textsf{Ohio}(1)$), so no order works.

> [!key]- Answers (b)
> First the table. If $M$ halts on $w$, $\textsf{AuroraBorealis}$ **rejects** $\mathtt{STEAMED}$, $\mathtt{HAMS}$, $\mathtt{UTICA}$ and accepts everything else. If $M$ hangs, it **hangs** on those three strings and accepts everything else. Either way it never accepts $\mathtt{STEAMED}$, so $\langle\textsf{AuroraBorealis}\rangle\notin\textsf{Chalmers}$ and $\textsf{DecideHalt}$ always rejects.
> 1. **Yes.** $\mathtt{ALBANY}$ is not one of the three strings, so the machine returns $\textsf{True}$ without running $M$.
> 2. **No.** If $M$ accepts $w$, then $M$ halts, so $\textsf{AuroraBorealis}$ rejects $\mathtt{STEAMED}$, and $\textsf{SuperNintendo}$ rejects.
> 3. **Yes.** $\textsf{AuroraBorealis}$ hangs on $\mathtt{STEAMED}$, so it does not accept it, so $\textsf{SuperNintendo}$ (and $\textsf{DecideHalt}$) rejects.
> 4. **No.** $\textsf{DecideHalt}$ rejects every input, including every $\langle M, w\rangle$ with $M$ halting on $w$. (The repair: after running $M$, return $\textsf{True}$ for those strings.)
> 5. **Yes.** $\textsf{Chalmers} = \{\langle M\rangle \mid \{\mathtt{STEAMED}, \mathtt{HAMS}\}\subseteq\textsf{Accept}(M)\}$ depends only on the language; a machine that accepts everything is in it and one that rejects everything is not, so Rice's theorem applies.

> [!trap] Where the points go
> - (a)1 is deliberately subtle: the tight answer is $\Theta(n^2)$. Whether a loose $O(n^2\log n)$ counts as true depends on the key; on the same kind of item in test 2 ($4T(n/4)+O(n^2)$) the Fall 2025 instructor said No ([[5-lecture-log/fa25/2025-12-09|review day]]).
> - (b): "hangs" is not "rejects". A machine that never halts on $x$ does not reject $x$ — it fails to accept it. Items (2)–(4) turn on exactly that.

## Problem 3 — Counting AVL-balanced vertices

> [!question] Problem 3
> $T$ is a full binary tree (every node has two children or none). The **height** of a vertex is the length of the longest path from it down to a leaf (a leaf has height 0). A vertex is **AVL-balanced** if it is a leaf or the heights of its two children differ by at most 1. Describe and analyze an algorithm to compute the number of AVL-balanced vertices in $T$.

> [!tip] Recognize it
> **Type:** a tree problem in which each vertex's answer depends only on numbers computed at its children — a single post-order traversal that returns several values ([[concepts/dynamic-programming-on-trees]]). **Approach:** return the height *and* the count from each recursive call. Template: [[0-toolkit/02-proof-templates#17-proving-a-recursive-algorithm-correct|recursive algorithm]].

> [!key]- Answer
> For every vertex $v$, let $\textsf{AVL}(v)$ return the pair $(h(v), c(v))$: the height of $v$, and the number of AVL-balanced vertices in the subtree rooted at $v$. The answer is $c(\text{root})$.
>
> ```text
> AVL(v):
>   if v is a leaf
>     return (0, 1)
>   (hL, cL) ← AVL(left child of v)
>   (hR, cR) ← AVL(right child of v)
>   h ← 1 + max(hL, hR)
>   c ← cL + cR
>   if |hL − hR| ≤ 1
>     c ← c + 1
>   return (h, c)
> ```
>
> **Correct** by induction on the height of $v$: a leaf has height 0 and is balanced; otherwise the calls return the children's heights and counts, $h(v) = 1 + \max$ of the children's heights by definition, and the vertices of $v$'s subtree are $v$ and the vertices of its two subtrees.
>
> **Time.** Each vertex is visited once and does $O(1)$ work besides its calls: **$O(n)$** for an $n$-node tree.

> [!trap] Where the points go
> - Computing the height of each child by a separate traversal at every vertex costs $O(n)$ per vertex, $O(n^2)$ on a long, thin tree. The point of the pair is to get the height for free.
> - Leaves count: by definition every leaf is AVL-balanced.

> [!exam] How this is graded
> As a recursive algorithm ([[0-toolkit/06-how-exams-are-graded#11-recursive-algorithms|§11]]): say what the function returns, *in terms of its argument*, before the code; base case; recursive case; running time. A memoized "dynamic program" over the tree is equally fine and graded the same way ([[0-toolkit/06-how-exams-are-graded#12-dynamic-programming|§12]]).

## Problem 4 — NP-hardness: choose one

> [!question] Problem 4
> Prove **one** of these NP-hard (and say which one you chose).
>
> **(a)** A **Hamiltonian bicycle** in a graph $G$ is a pair of simple cycles in $G$ with identical lengths such that every vertex of $G$ lies on exactly one of the two cycles. Deciding whether an undirected graph has a Hamiltonian bicycle is NP-hard.
>
> **(b)** A **clique partition** of $G = (V, E)$ is a partition of $V$ into disjoint subsets $V_1\cup\cdots\cup V_k$ such that every pair of vertices in each $V_i$ is joined by an edge; its size is $k$. Deciding whether $G$ has a clique partition of size 3 is NP-hard.

> [!tip] Recognize it
> **Type:** NP-hardness, and the problem name tells you where to start. (a) is "Hamiltonian cycle, twice" — reduce from $\textsf{HamCycle}$. (b) is "partition into 3 groups with a pairwise condition" — that is 3-coloring, with "joined" in place of "not joined", so reduce from $\textsf{3Color}$ through the complement. **Approach:** [[0-toolkit/02-proof-templates#23-proving-a-problem-np-hard|the NP-hardness template]]: an arbitrary instance of the known problem in, an instance of the new one out, then both directions. (a) is shorter; pick it unless you trust the complement trick more.

> [!key]- Answer (a): from Hamiltonian cycle
> **Reduce from** $\textsf{HamCycle}$: does an undirected graph have a simple cycle through every vertex?
>
> **The reduction.** Given an undirected graph $G$ with $n$ vertices, output $G' = G\sqcup G$: two disjoint copies of $G$, with no edges between them. This takes $O(V + E)$ time.
>
> **$G$ has a Hamiltonian cycle ⟹ $G'$ has a Hamiltonian bicycle.** Take the cycle in each copy. They are simple, both have length $n$, and every vertex of $G'$ is on exactly one of them.
>
> **$G'$ has a Hamiltonian bicycle ⟹ $G$ has a Hamiltonian cycle.** There are no edges between the copies, so each of the two cycles lies inside one copy. The cycles cover all $2n$ vertices and have the same length, so each has exactly $n$ vertices. They cannot both lie in the same copy (it has only $n$ vertices), so each copy contains one cycle, and that cycle passes through all $n$ vertices of the copy: a Hamiltonian cycle of $G$.
>
> The reduction runs in polynomial time, so Hamiltonian bicycle is NP-hard. $\blacksquare$

> [!key]- Answer (b): from 3-coloring
> **Reduce from** $\textsf{3Color}$: can the vertices of $G$ be colored with 3 colors so that every edge has two different colors?
>
> **The reduction.** Given $G = (V, E)$ with $n$ vertices: if $n < 3$, output three isolated vertices (a yes-instance, since every graph with at most 2 vertices is 3-colorable). Otherwise output the complement $\overline{G} = (V, \overline{E})$, where $uv\in\overline{E}$ exactly when $u\ne v$ and $uv\notin E$. This takes $O(n^2)$ time.
>
> **$G$ is 3-colorable ⟹ $\overline{G}$ has a clique partition of size 3.** The color classes are independent in $G$, so they are cliques in $\overline{G}$. If fewer than three colors are used, then because $n\ge 3$ some class has at least two vertices; move one of them into an empty class (one vertex is a clique, and a subset of a clique is a clique) until all three classes are non-empty.
>
> **$\overline{G}$ has a clique partition $V_1, V_2, V_3$ ⟹ $G$ is 3-colorable.** Each $V_i$ is a clique in $\overline{G}$, so it is independent in $G$; color the vertices of $V_i$ with color $i$.
>
> The reduction runs in polynomial time, so clique partition of size 3 is NP-hard. $\blacksquare$

> [!trap] Where the points go
> - **Direction.** Start from an arbitrary instance of the *known* problem. "Given a graph with a Hamiltonian bicycle, …" earns nothing (rubric: structurally unsound, and nothing else counts).
> - (a): the "if" direction must say **why each cycle stays in one copy** (no edges between copies) and why they cannot share a copy (counting). Using only one copy of $G$ fails: a single Hamiltonian cycle is not a pair of cycles.
> - (b): "size 3" means three non-empty parts; a 3-coloring may use only two colors, so the move-one-vertex step and the $n<3$ case are part of the proof.

> [!exam] How this is graded
> NP-hardness rubric ([[0-toolkit/06-how-exams-are-graded#14-np-hardness|§14]]): **1** for a reasonable problem to reduce from, **2** for a structurally sound reduction (arbitrary instance of the known problem in, polynomial time), **2** for a correct one, **2** for each direction, **1** for "polynomial time". Write "I choose (a)" first.

## Problem 5 — Shortest walks that never repeat a color

> [!question] Problem 5
> $G = (V, E)$ is a directed graph with positive edge weights $w(e)$, and $s, t$ are vertices.
>
> **(a)** Each **vertex** is colored orange, green or purple. Find the shortest walk from $s$ to $t$ that never visits two consecutive vertices with the same color.
>
> **(b)** Each **edge** is colored orange, green or purple. Find the shortest walk from $s$ to $t$ that never traverses two consecutive edges with the same color.

> [!tip] Recognize it
> **Type:** graph reduction to shortest paths ([[0-toolkit/02-proof-templates#22-solving-a-problem-by-graph-reduction|template]]). **Approach:** ask what you must remember to know which next step is legal. In (a), nothing: legality is a property of one edge, so delete the bad edges. In (b), the color of the last edge: put it in the vertex. Same family: [[3-homework-and-exams/midterm-2-practice-2|Midterm 2 practice 2]] (rainbow walks), [[3-homework-and-exams/hw8-graph-algorithms|HW8]] (layers).

> [!key]- Answer (a)
> - **The graph.** $G_a = (V, E_a)$ with $E_a = \{u\to v\in E \mid \textsf{color}(u)\ne\textsf{color}(v)\}$, same weights.
> - **Why.** Consecutive vertices of a walk are the ends of one edge, so a walk avoids two consecutive equal colors exactly when all its edges are in $E_a$.
> - **The problem.** Shortest path from $s$ to $t$ in $G_a$, by **Dijkstra** (weights are positive).
> - **Time.** $O(E)$ to build, **$O(E\log V)$** for Dijkstra.

> [!key]- Answer (b)
> - **The vertices.** $(v, c)$ for every $v\in V$ and $c\in\{\text{orange}, \text{green}, \text{purple}\}$, meaning "at $v$, having arrived along an edge of color $c$", plus a start vertex $(s, \ast)$ for the empty walk: $3V + 1$ vertices.
> - **The edges.** For every edge $u\to v$ of color $c'$ and weight $w$: an edge $(u, c)\to(v, c')$ of weight $w$ for each color $c\ne c'$, and also $(s,\ast)\to(v, c')$ if $u = s$. At most $3E$ edges.
> - **Why.** Paths from $(s,\ast)$ in this graph correspond exactly to valid walks from $s$ in $G$ with the same weight: the second coordinate is the color of the last edge, and an edge of the same color is never offered.
> - **The problem.** Shortest paths from $(s,\ast)$ by **Dijkstra**; the answer is $\min_c \textsf{dist}(t, c)$ (and 0 if $s = t$).
> - **Time.** $O(V + E)$ vertices and edges, so **$O(E\log V)$**.

> [!trap] Where the points go
> - In (b), deleting edges cannot work: whether an edge is allowed depends on the edge before it. Without the color in the vertex, Dijkstra's "first arrival at $v$ is best" is false — the best arrival may be the wrong color.
> - These are *walks*: a shortest valid walk may revisit a vertex (arriving once in green and once in orange). That is fine for Dijkstra on the state graph, and it is why "find a simple path" approaches fail.
> - Breadth-first search ignores the weights.

> [!exam] How this is graded
> Graph-reduction rubric ([[0-toolkit/06-how-exams-are-graded#13-graph-reductions|§13]]) for each part: the graph (vertices as explicit tuples and edges with weights), the problem on it and how the answer is read off, the algorithm (Dijkstra as a black box), and the time in terms of the input's $V$ and $E$.

## Problem 6 — Vankin's Mile and Vankin's Niknav

> [!question] Problem 6
> **Vankin's Mile** is played on an $n\times n$ grid of numbers (positive, negative or zero). The player puts a token on any square; on each turn it moves one square right or one square down; the game ends when the token moves off the board. The score is the sum of the values of the squares the token lands on (the first square included). In the handout's grid, the left path scores $7 - 2 + 3 + 5 + 6 - 4 + 8 + 0 = 23$ and the right path $8 - 4 + 1 + 5 + 1 - 4 + 8 = 15$.
>
> | | | | | |
> |---|---|---|---|---|
> | −1 | 7 | −2 | 10 | −5 |
> | 8 | −4 | 3 | −6 | 0 |
> | 5 | 1 | 5 | 6 | −5 |
> | −7 | −4 | 1 | −4 | 8 |
> | 7 | 1 | −9 | 4 | 0 |
>
> **(a)** Compute the maximum possible score.
>
> **(b)** In **Vankin's Niknav**, the sequence of values the token touches must also be a palindrome (the right path above is valid, the left one is not). Compute the maximum possible score.

> [!tip] Recognize it
> **Type:** dynamic programming. (a) is the classic grid recurrence: what happens on the first move? (b) adds a palindrome condition, and palindromes are checked from **both ends at once** — the same idea as the longest palindromic subsequence ([[3-homework-and-exams/final-practice-2#problem-4--palindromic-subsequences|test 2, Problem 4]]): two tokens, one walking forward from the start, one backward from the end. Template: [[0-toolkit/02-proof-templates#20-writing-up-a-dynamic-program|dynamic program]].

> [!key]- Answer (a)
> **Function.** $\textsf{Mile}(i, j)$ = the largest score of a game whose token starts on square $(i, j)$, for $1\le i, j\le n+1$; a square in row $n+1$ or column $n+1$ is off the board, and its value is 0. The answer is $\max_{1\le i, j\le n}\textsf{Mile}(i, j)$.
>
> **Recurrence.**
> $$
> \textsf{Mile}(i, j) = \begin{cases} 0 & \text{if } i = n+1 \text{ or } j = n+1\\ A[i, j] + \max\{\textsf{Mile}(i+1, j),\ \textsf{Mile}(i, j+1)\} & \text{otherwise.}\end{cases}
> $$
> **Memoization and order.** An array $\textsf{Mile}[1\,..\,n+1, 1\,..\,n+1]$, filled with $i$ from $n+1$ down to 1 in the outer loop and $j$ from $n+1$ down to 1 in the inner loop.
>
> **Time.** $O(n^2)$ entries, $O(1)$ each, plus the final maximum: **$O(n^2)$**.
>
> On the handout's grid the answer is **29**, not 23: start in row 2, column 1 and touch $8, 5, 1, 5, 6, -4, 8$. (The handout only says the left path *can* score 23.)

> [!key]- Answer (b)
> **Function.** For squares $(i, j)$ and $(k, l)$, let $\textsf{Pal}(i, j, k, l)$ be the largest total of a right/down path from $(i, j)$ to $(k, l)$ whose sequence of values is a palindrome, or $-\infty$ if there is none. A game's last square is on the bottom row or the right column (it then moves off), so the answer is
> $$
> \max\big\{\textsf{Pal}(i, j, k, l) \bigm| 1\le i, j\le n,\ k = n \text{ or } l = n\big\}.
> $$
> **Recurrence.** Write $d = (k - i) + (l - j)$ for the number of moves from $(i,j)$ to $(k,l)$.
> $$
> \textsf{Pal}(i, j, k, l) = \begin{cases} -\infty & \text{if } k < i \text{ or } l < j \text{ or } A[i, j]\ne A[k, l]\\ A[i, j] & \text{if } d = 0\\ 2A[i, j] & \text{if } d = 1\\ 2A[i, j] + \max\limits_{\substack{(i', j')\in\{(i+1, j), (i, j+1)\}\\ (k', l')\in\{(k-1, l), (k, l-1)\}}}\textsf{Pal}(i', j', k', l') & \text{otherwise.}\end{cases}
> $$
> The two ends of a palindrome are equal; remove them, and what is left is a palindrome on a path from the second square to the second-to-last square — one of the four combinations.
>
> **Memoization and order.** A four-dimensional array over all $(i, j, k, l)\in[1\,..\,n]^4$, filled by increasing $d$ (every call has $d$ smaller by 2).
>
> **Time.** $n^4$ entries, $O(1)$ each: **$O(n^4)$** time and space.
>
> On the handout's grid the answer is **15**: the right path is optimal.

> [!trap] Where the points go
> - (a): the game cannot stop early — it ends only by leaving the board — so the recurrence must not offer "stop here and score 0" on an interior square. And every square can be the start: take the maximum over all of them.
> - (b): a two-index $\textsf{Niknav}(i, j)$ cannot tell whether a path is a palindrome; the information needed is both ends. Do not forget that the last square must be on the edge of the board.

> [!exam] How this is graded
> Dynamic-programming rubric ([[0-toolkit/06-how-exams-are-graded#12-dynamic-programming|§12]]) for each part: **3** for an English description of the function with its parameters and how the final answer is read from it, **4** for the recurrence (base cases included), **3** for the memoization structure, the evaluation order and the running time.

## Problem 7 — A DFA and a fooling set

> [!question] Problem 7
> **(a)** $L_a$ is the set of strings $w\in\{\mathtt{0},\mathtt{1},\mathtt{2}\}^*$ such that $\#(\mathtt{1}, w) + 2\cdot\#(\mathtt{2}, w)$ is divisible by 3; it contains $\mathtt{0012}$, $\mathtt{20210202}$ and $\varepsilon$, but not $\mathtt{121}$ or $\mathtt{0122210}$. Describe a DFA or NFA for $L_a$ with mnemonic state names.
>
> **(b)** $L_b$ is the set of strings $w\in\{\mathtt{0},\mathtt{1},\mathtt{2}\}^*$ in which $\#(\mathtt{0}, w)$, $\#(\mathtt{1}, w)$ and $\#(\mathtt{2}, w)$ are all different; it contains $\mathtt{110212}$ and $\mathtt{20220}$, but not $\mathtt{01212}$, $\mathtt{2120210}$ or $\varepsilon$. Prove that $L_b$ is not regular.

> [!tip] Recognize it
> (a) "a count mod $k$" is a $k$-state DFA that keeps the count mod $k$ ([[0-toolkit/02-proof-templates#5-describing-a-dfa|describing a DFA]]). (b) "compare unbounded counts" is not regular: a fooling set of strings that differ in one count, and a suffix that fixes the other counts so exactly one of the two ends up in $L_b$ ([[0-toolkit/02-proof-templates#7-fooling-set-proof|fooling-set template]], [[concepts/fooling-sets]]).

> [!key]- Answer (a)
> States $\textsf{mod0}, \textsf{mod1}, \textsf{mod2}$, where $\textsf{mod}r$ means "$\#(\mathtt{1}, w) + 2\#(\mathtt{2}, w)\equiv r \pmod 3$ for the input read so far". Start and only accepting state: $\textsf{mod0}$. Reading the digit $a$ adds $a$ to the sum:
>
> | state | $\mathtt{0}$ | $\mathtt{1}$ | $\mathtt{2}$ |
> |---|---|---|---|
> | $\textsf{mod0}$ (start, accepting) | $\textsf{mod0}$ | $\textsf{mod1}$ | $\textsf{mod2}$ |
> | $\textsf{mod1}$ | $\textsf{mod1}$ | $\textsf{mod2}$ | $\textsf{mod0}$ |
> | $\textsf{mod2}$ | $\textsf{mod2}$ | $\textsf{mod0}$ | $\textsf{mod1}$ |

> [!key]- Answer (b)
> Let $F = \mathtt{0}^* = \{\mathtt{0}^i \mid i\ge 0\}$, which is infinite. Take any two distinct strings $x = \mathtt{0}^i$ and $y = \mathtt{0}^j$ in $F$ ($i\ne j$), and let $z = \mathtt{1}^j\mathtt{2}^{i+j+1}$.
> - $xz = \mathtt{0}^i\mathtt{1}^j\mathtt{2}^{i+j+1}$ has counts $i$, $j$ and $i+j+1$, which are all different ($i\ne j$, and $i+j+1$ is larger than both), so $xz\in L_b$.
> - $yz = \mathtt{0}^j\mathtt{1}^j\mathtt{2}^{i+j+1}$ has as many $\mathtt{0}$s as $\mathtt{1}$s, so $yz\notin L_b$.
>
> So $F$ is an infinite fooling set for $L_b$, and $L_b$ is not regular. $\blacksquare$

> [!trap] Where the points go
> - The suffix must work for **every** pair $i\ne j$. $z = \mathtt{1}^j$ alone fails: $\mathtt{0}^0\mathtt{1}^1$ has $\#(\mathtt{0}) = \#(\mathtt{2}) = 0$, so it is not in $L_b$ either.
> - Say "distinct strings $x$ and $y$ in $F$" and name the suffix in terms of both; the rubric gives the points for the set, the suffix, and the two membership claims.

> [!exam] How this is graded
> (a) with the DFA rubric ([[0-toolkit/06-how-exams-are-graded#6-dfas-and-nfas|§6]]): the states, start and accepting states, the transitions, and the mnemonic names. (b) with the fooling-set rubric ([[0-toolkit/06-how-exams-are-graded#7-fooling-sets|§7]]): the infinite set, then for an arbitrary pair a distinguishing suffix and the two membership arguments.

### Sources for this page
Problems from the CS/ECE 374 A (Fall 2026) "Practice Final Exam 1" handout, paraphrased; no official solutions had been posted on Dec 5, so the solutions are ours. Checked by `tools/checks/exams_final.py` (practice final 1 section): the counterexamples and the reduction of Problem 1(b)3 on every graph with at most 5 vertices; the recurrences numerically; the forest; the cyclic $\textsf{Ohio}$ example and the read-before-write of increasing $i$; Professor Skinner's reduction on a model of $M$'s three behaviors; the AVL count against brute force on 400 random full binary trees; both NP-hardness reductions against brute force for both problems (every graph with at most 4 or 5 vertices, plus random larger ones); both shortest-walk reductions against a best-first search over all walks; both Vankin dynamic programs against all games on 300 random grids, and the example's 23, 15, 29 and 15; the DFA against the definition of $L_a$ on all strings up to length 8; the fooling-set suffix for all $i\ne j < 12$.
