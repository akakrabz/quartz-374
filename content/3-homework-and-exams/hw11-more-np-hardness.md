---
title: "HW11 — more NP-hardness: dandelions, triangle-free sets and a game map, worked through"
description: "Homework 11 (CS/ECE 374 A, Fall 2026) explained for someone meeting NP-hardness proofs for the first time, from the student's own solutions, each re-derived and checked by script: dandelions are NP-hard by a reduction from Hamiltonian path (one hub vertex and n pendant edges), triangle-free sets by a reduction from independent set (turn every edge into a triangle), the most valuable path through a game map by a reduction from subset sum (damage and worth equal, health t + 1), why a running time of O(k(V + E)) does not prove P = NP, and the handout's own solved problem, double-Hamiltonian tours, with the reason a self-loop gadget fails."
tags: [homework, algorithms, complexity]
---

*Homework 11 · CS/ECE 374 A, Fall 2026 · due Tuesday, December 1 · more NP-hardness · the method: [[2-algorithms/12-np-hardness|Chapter 12]], [[concepts/polynomial-time-reductions|polynomial-time reductions]], [[concepts/np-hardness|NP-hardness]] · the rubric: [[0-toolkit/06-how-exams-are-graded#14-np-hardness|how exams are graded §14]] · the write-up template: [[0-toolkit/02-proof-templates#23-proving-a-problem-np-hard|proof templates §23]] · in class: [[5-lecture-log/2026-11-10|Nov 10]], [[5-lecture-log/2026-11-12|Nov 12]] · previous: [[3-homework-and-exams/hw10-np-hardness|HW10]] · [[3-homework-and-exams/index|all homework]]*

> [!abstract] In one breath
> Every part of this homework is the same job: show that a new problem $Y$ is NP-hard by turning instances of a problem $X$ that is already known to be NP-hard into instances of $Y$, quickly and without changing the answer. The art is choosing $X$ and the gadget. **Dandelions** contain a long path, so start from **Hamiltonian path** and add a hub that only a long path can reach. **Triangle-free sets** forbid a pattern among the chosen vertices, as **independent sets** do for pairs, so turn every edge into a triangle. The **game map** asks for a total worth while a health budget caps the total damage; make damage equal worth and the two inequalities pin the total to one number, which is **subset sum**. Part 2(b) is the reason subset sum can be NP-hard at all: an algorithm whose time grows with the *value* of a number is not polynomial. **Problem 3**, solved in the handout, shows a gadget that works and one that does not.

> [!note] Where these solutions come from
> This page writes up the student's own solutions (a draft of December 1), each re-derived and checked by `tools/checks/hw11.py`. No official solutions had been posted when it was written. Where the draft had a gap or an imprecise word, the page gives the complete version, and a box titled **Changed from the draft** says exactly what differs. Problem 3 is solved in the handout itself; its solution is explained, not copied.

## 0. How an NP-hardness proof works, if this is your first one

**The goal.** "$Y$ is NP-hard" means: if $Y$ had a polynomial-time algorithm, every problem in NP would have one. Nobody knows how to prove that directly for a new problem, so we borrow the hardness of a problem $X$ that is already known to be NP-hard (the handout lists the ones you may use: 3SAT, IndependentSet, Clique, VertexCover, HamiltonianPath, HamiltonianCycle, SubsetSum, Partition and others).

**The direction.** Reduce **from** the known problem **to** the new one: an algorithm that takes any instance of $X$ and builds an instance of $Y$ with the same answer. Then a fast algorithm for $Y$ would solve $X$ fast too, and $X$ is believed to have none. Getting this backwards (using $X$ to solve $Y$) proves nothing and is worth at most 1 point. → [[5-lecture-log/2026-11-10|lecture of Nov 10]], [[concepts/polynomial-time-reductions]]

**What a complete answer contains** (the [[0-toolkit/06-how-exams-are-graded#14-np-hardness|rubric]]):

1. **The known problem** you reduce from.
2. **The construction**: an algorithm that takes an *arbitrary* instance of $X$, and nothing else, and builds an instance of $Y$. It may not know the answer. It does not know a Hamiltonian path or an independent set, only the graph.
3. **"Polynomial time"**, with the reason: how large the built instance is.
4. **The "only if" direction (⇒)**: a YES instance of $X$ becomes a YES instance of $Y$. Usually you take the solution of $X$ that exists and build a solution of $Y$ from it.
5. **The "if" direction (⇐)**: if the built instance of $Y$ is a YES instance, so was the instance of $X$. This is the direction people forget, and the one where the gadget earns its keep: you must take an *arbitrary* solution of $Y$, possibly a strange one, and extract a solution of $X$.

**How to find a reduction.** Look at what a solution of $Y$ looks like, find a known problem whose solutions look like part of it, and add pieces (gadgets) that force any solution of $Y$ to contain a solution of $X$. Then test the gadget against the "if" direction: imagine the most uncooperative solution of $Y$ and check that it still gives you a solution of $X$. Problem 3 shows what happens when it does not.

## 1(a). Dandelions

> [!question] Problem 1(a)
> A **dandelion of length $\ell$** is a path of length $\ell$ with exactly $\ell$ new edges attached to one end. Prove that it is NP-hard to decide, given an undirected graph $G$ and an integer $\ell$, whether $G$ contains a dandelion of length at least $\ell$ as a subgraph.

Here the length of a path is its number of edges, and the $\ell$ extra edges (the "petals") lead to vertices that are not on the path.

### Finding the reduction

A dandelion of length $\ell$ contains a path with $\ell$ edges, and long paths are what **Hamiltonian path** is about: does $G$ have a path through all $n$ vertices, that is, a path of length $n-1$? Two things need fixing. The petals have to come from somewhere, and a dandelion's path could sit anywhere, so we must make sure a long path in the new graph really is a long path in $G$.

The fix is one **hub** vertex $s$. Join $s$ to every vertex of $G$, so that a Hamiltonian path of $G$ can be extended by one edge to start at $s$ (length $n$). Then hang $n$ **pendant** vertices $p_1,\dots,p_n$ on $s$ to serve as petals. The hub is the only vertex with enough edges to be the dandelion's head, and that is what makes the "if" direction work.

### The answer

> [!success] Reduction from HamiltonianPath
> Given $G = (V, E)$ with $n$ vertices:
>
> - If $n \le 1$, $G$ trivially has a Hamiltonian path; output a fixed YES instance (for example a single edge with one petal, and $\ell = 1$).
> - Otherwise build $H$: start with $G$; add a vertex $s$ adjacent to every vertex of $V$; add $n$ vertices $p_1, \dots, p_n$, each adjacent only to $s$.
> - Output the instance $(H, \ell = n)$.
>
> **Polynomial time:** $H$ has $2n + 1$ vertices and $\lvert E\rvert + 2n$ edges, built in $O(n + \lvert E\rvert)$ time.
>
> **Claim:** $G$ has a Hamiltonian path $\iff$ $H$ has a dandelion of length at least $n$.

**(⇒)** Let $v_1, \dots, v_n$ be a Hamiltonian path of $G$. Then $s, v_1, \dots, v_n$ is a path of length $n$ in $H$ (the first edge is one of the hub's edges). The $n$ edges $sp_1, \dots, sp_n$ are attached to its end $s$ and lead off the path. That is a dandelion of length $n$.

**(⇐)** Let $H$ contain a dandelion of length $L \ge n$, with path $u_0, u_1, \dots, u_L$ and its $L$ petals at $u_0$.

- **The head must be the hub.** In the dandelion, $u_0$ has $L$ petal edges and one path edge, so its degree in $H$ is at least $L + 1 \ge n + 1$. But a vertex of $V$ has at most $n - 1$ neighbors in $G$ plus $s$, so degree at most $n$; and each $p_i$ has degree 1. So $u_0 = s$.
- **The rest of the path lies in $G$.** $u_1, \dots, u_L$ is a path in $H - s$, which is $G$ plus the vertices $p_i$, now with no edges at all. The path has $L \ge 2$ vertices, so each of its vertices has an edge on it, and none can be a $p_i$. So the path lies in $G$.
- **It is Hamiltonian.** It has $L \ge n$ distinct vertices of $G$, and $G$ has only $n$. So $L = n$ and $u_1, \dots, u_n$ is a Hamiltonian path of $G$.

So Dandelion is NP-hard. $\blacksquare$

> [!example] Two small cases
> - $G$ is the path $a - b - c$ ($n = 3$). In $H$, the path $s, a, b, c$ with petals $sp_1, sp_2, sp_3$ is a dandelion of length 3.
> - $G$ is a star: centre $a$, leaves $b, c, d$ ($n = 4$). It has no Hamiltonian path (a path can pass through the centre only once, so it reaches at most two leaves). The longest dandelion in $H$ has length 3, not 4, as the reduction requires.

> [!trap] What goes wrong without the details
> - **The degree argument is the whole "if" proof.** Without it, a dandelion could have its head somewhere in $G$ and borrow $s$ as part of its path, and nothing would follow.
> - **The case $n = 1$.** $H$ is then the path $v_1 - s - p_1$, and the dandelion $s, p_1$ with petal $sv_1$ has a path that is *not* in $G$. The claim is still true, but the proof's step "the path lies in $G$" fails, so tiny inputs get their own line.

> [!note] Changed from the draft
> The draft assumed $n \ge 2$ without saying what happens otherwise; a reduction has to accept every instance, so the case $n \le 1$ is now handled first. The draft also went from "a path in $H - s$" to "this path lies in $G$" without saying why the isolated $p_i$ cannot be on it; that sentence is added. The construction, the claim and both directions are as in the draft.

## 1(b). Triangle-free sets

> [!question] Problem 1(b)
> A set $S$ of vertices of an undirected graph $G$ is **triangle-free** if for every three distinct vertices $u, v, w \in S$, at least one of the edges $uv$, $uw$, $vw$ is missing from $G$. Prove that it is NP-hard to decide, given $G$ and an integer $k$, whether $G$ has a triangle-free set of $k$ vertices.

### Finding the reduction

An **independent set** forbids a pattern among chosen vertices: no two of them adjacent. A triangle-free set forbids a bigger pattern: no three pairwise adjacent. The two problems become the same if every edge $uv$ of $G$ is *made into* a triangle: then "$u$ and $v$ both chosen" is close to "a triangle chosen". So for every edge $uv$, add a new vertex $x_{uv}$ joined to $u$ and $v$.

That is not yet enough on its own, because the new set may simply choose the extra vertices. So we also raise the target by $m$, the number of edges: the triangle-free set has room for all the $x_{uv}$, and the question is whether $k$ original vertices fit beside them.

### The answer

> [!success] Reduction from IndependentSet
> Given $G = (V, E)$ with $m$ edges and an integer $k$, build $H$: start with $G$; for every edge $uv\in E$, add a vertex $x_{uv}$ adjacent to exactly $u$ and $v$. Output $(H, k + m)$.
>
> **Polynomial time:** $H$ has $\lvert V\rvert + m$ vertices and $3m$ edges.
>
> **Claim:** $G$ has an independent set of size $k$ $\iff$ $H$ has a triangle-free set of size $k + m$.

**A fact about the triangles of $H$.** Each $x_{uv}$ has exactly two neighbours, $u$ and $v$, and they are adjacent. So the only triangle containing $x_{uv}$ is $\{u, v, x_{uv}\}$, and every other triangle of $H$ uses only vertices of $G$: it is a triangle of $G$.

**(⇒)** Let $S$ be an independent set of size $k$, and let $T = S \cup \{x_e : e \in E\}$, of size $k + m$.

- A triangle of $G$ inside $T$ would need three vertices of $S$, pairwise adjacent. $S$ has no adjacent pair at all.
- A triangle $\{u, v, x_{uv}\}$ inside $T$ would need $u, v \in S$ with $uv$ an edge. Impossible again.

So $T$ is triangle-free.

**(⇐)** Let $T$ be a triangle-free set of $H$ with $\lvert T\rvert = k + m$. $T$ may contain both ends of some edges of $G$, so we repair it one edge at a time.

- **The repair step.** While some edge $uv \in E$ has $u, v \in T$: then $x_{uv} \notin T$, because $\{u, v, x_{uv}\}$ would be a triangle in $T$. Replace $u$ by $x_{uv}$.
- **It keeps $T$ triangle-free.** Any triangle in the new set must contain $x_{uv}$ (otherwise it was already in $T$), and the only such triangle contains $u$, which has just left.
- **It keeps $\lvert T\rvert$ and it stops.** Each step swaps one vertex for one, and removes one vertex of $V$ from $T$; there are only $\lvert V\rvert$ of those.
- **At the end**, no edge of $G$ has both ends in $T$, so $T \cap V$ is an independent set of $G$. At most $m$ vertices of $T$ are extra vertices, so $\lvert T \cap V\rvert \ge k + m - m = k$. Any $k$ of its vertices form an independent set of size $k$.

So TriangleFree is NP-hard. $\blacksquare$

> [!example] The triangle $a, b, c$ ($m = 3$)
> Its largest independent set has 1 vertex, so the reduction asks for a triangle-free set of $1 + 3 = 4$ vertices in $H$, and $H$'s largest one has exactly 4. The set $\{a, b, x_{bc}, x_{ca}\}$ is triangle-free but contains the edge $ab$. The repair step replaces $a$ by $x_{ab}$: $\{b, x_{ab}, x_{bc}, x_{ca}\}$, still triangle-free, and its one original vertex $b$ is an independent set of size 1.

> [!trap] Why the repair step is needed
> The tempting shortcut, "$T$ is triangle-free, so $T \cap V$ is independent", is false: $T$ can contain an edge $uv$ of $G$ as long as $x_{uv}$ is left out, as in the example. The exchange argument is what turns an arbitrary solution into a tidy one. This is the uncooperative-solution test of §0 in action.

> [!note] Changed from the draft
> The last step of the draft concluded "an independent set of size $k$" from a set of size at least $k$; the words "any $k$ of its vertices" are added. Everything else is as in the draft.

## 2(a). The most valuable path through a game map

> [!question] Problem 2 (setting) and part (a)
> A map is a directed acyclic graph $G = (V, E)$ with a start vertex $s$ and a boss vertex $b$. Entering a vertex $v$ deals $\mathit{Damage}(v) \ge 0$ damage; the player character (PC) starts with health $k \ge 1$ and dies if their health reaches 0 or less. Each vertex holds relics of total $\mathit{Worth}(v)$. A path from $s$ to $b$ scores the total worth of its vertices if the PC survives it, and $-\infty$ otherwise.
>
> (a) Prove that it is NP-hard to decide, given $G$, $s$, $b$, $\mathit{Damage}$, $\mathit{Worth}$, $k$ and a target $T$, whether some path from $s$ to $b$ has score at least $T$.

### Finding the reduction

The problem has numbers on vertices, a budget that the total damage must stay under, and a target that the total worth must reach. Choosing a path is choosing which vertices to collect. That is **subset sum** in disguise: given positive integers $x_1, \dots, x_n$ and a target $t$, is there a subset that adds up to exactly $t$?

Two ideas make the disguise exact:

- **A chain of optional detours** lets a path pick any subset: at step $i$ the path either goes straight on (skip $x_i$) or through a detour vertex $y_i$ (take $x_i$).
- **Damage equal to worth** turns the two constraints into a squeeze: surviving says the total is **at most** $t$, the target says it is **at least** $t$, so it is exactly $t$.

### The answer

> [!success] Reduction from SubsetSum
> Given positive integers $x_1, \dots, x_n$ and a target $t$, build:
>
> - vertices $c_0, c_1, \dots, c_n$ and $y_1, \dots, y_n$, with $s = c_0$ and $b = c_n$;
> - for each $i$, the edges $c_{i-1} \to c_i$ (skip $x_i$) and $c_{i-1} \to y_i \to c_i$ (take $x_i$);
> - $\mathit{Damage}(y_i) = \mathit{Worth}(y_i) = x_i$, and $\mathit{Damage}(c_i) = \mathit{Worth}(c_i) = 0$;
> - starting health $k = t + 1$ (so $k \ge 1$, as the problem requires) and target $T = t$.
>
> **Polynomial time:** a dag with $2n + 1$ vertices and $3n$ edges; every number is copied from the input or, for $k$, incremented once.
>
> **Claim:** some subset of $x_1, \dots, x_n$ sums to $t$ $\iff$ some path from $s$ to $b$ has score at least $T$.

**A fact about the paths.** Every path from $s$ to $b$ passes $c_0, c_1, \dots, c_n$ in order and, between $c_{i-1}$ and $c_i$, either uses $y_i$ or not. So paths correspond one to one with subsets $I \subseteq \{1, \dots, n\}$, and the path for $I$ has total damage and total worth both equal to $\sum_{i\in I} x_i$. Damage is never negative, so health only goes down along a path: the PC survives the whole path exactly when the total damage is at most $k - 1 = t$. ($\mathit{Damage}(s) = 0$, so it does not matter whether the start vertex counts as entered.)

**(⇒)** If $\sum_{i\in I} x_i = t$, take the path through exactly the $y_i$ with $i \in I$. Its damage is $t = k - 1$, so the PC finishes with health 1 and survives; its score is $t = T$.

**(⇐)** If some path $P$ scores at least $T$, its score is not $-\infty$, so the PC survives it. With $I = \{i : y_i \in P\}$: surviving gives $\sum_{i\in I} x_i \le t$, the score gives $\sum_{i\in I} x_i \ge t$. So the subset $I$ sums to exactly $t$.

So the game-map problem is NP-hard. $\blacksquare$

> [!example] $x = (3, 5, 7)$, $t = 8$, so $k = 9$ and $T = 8$
> - Through $y_1$ and $y_2$: damage $8$, health $9 - 8 = 1$, score $8$. A YES certificate, matching $3 + 5 = 8$.
> - Through $y_2$ and $y_3$: damage $12 \ge 9$; the PC dies, score $-\infty$.
> - Through $y_3$ alone: the PC survives with score $7 \lt 8$.
>
> The best score over all eight paths is exactly 8.

> [!note] Changed from the draft
> Two clauses are added: that $k = t + 1 \ge 1$ meets the problem's condition on the starting health, and that "the health never drops below 1" uses $\mathit{Damage} \ge 0$ (health only goes down, so checking the end of the path is enough). The remark about the start vertex is new. The construction and both directions are as in the draft.

## 2(b). Why an $O(k(\lvert V\rvert + \lvert E\rvert))$ algorithm does not prove P = NP

> [!question] Problem 2(b)
> A developer found old code that computes the maximum score of any path from $s$ to $b$ in $O(k(\lvert V\rvert + \lvert E\rvert))$ time, and claims this proves P = NP. Explain why it does not. (A footnote adds that a later version runs in $O(r(\lvert V\rvert + \lvert E\rvert))$ time, where $r$ is the sum of all worths.)

The claim sounds right: 2(a) shows the problem is NP-hard, and here is an algorithm that looks polynomial. What breaks it is how the input is **measured**.

- **"Polynomial time" means polynomial in the length of the input**, the number of bits it takes to write it down.
- The number $k$ is written in binary, with about $\log_2 k$ bits. So $k$ can be **exponential in the input length**: a 64-bit number can be $2^{63}$. A running time that grows with $k$ itself is **pseudo-polynomial**: polynomial in the *value* of the numbers, not in their length.
- 2(a) is exactly such a case. It sets $k = t + 1$, and a subset-sum target $t$ with $b$ bits can be as large as $2^b$. Feeding 2(a) into the old code gives an $O(nt)$ algorithm for subset sum: the standard dynamic program, which is known and is not polynomial.
- To prove P = NP, the developer would need a running time polynomial in $\lvert V\rvert + \lvert E\rvert$ and the bit lengths of $k$, $\mathit{Damage}$ and $\mathit{Worth}$.
- The footnote's code fails for the same reason: $r$ is a sum of numbers given in binary, so it too can be exponential in the input length.

> [!tip] The same lesson elsewhere on the site
> Subset sum and Partition are NP-hard only because their numbers can be huge; with small numbers (written in unary, say) the dynamic program is polynomial. → [[2-algorithms/12-np-hardness#1212-subset-sum-from-vertex-cover|§12.12]], [[concepts/subset-sum]], [[2-algorithms/12-np-hardness-exercises#exercise-121--partition-in-pseudo-polynomial-time|Exercise 12.1]]

> [!note] Changed from the draft
> The draft said $O(k(\lvert V\rvert+\lvert E\rvert))$ "is exponential in the input size"; it **can be**, not always is (for small $k$ it is fast). The line about the footnote's $O(r(\lvert V\rvert+\lvert E\rvert))$ is added. The rest is as in the draft.

## 3. Double-Hamiltonian tours (solved in the handout)

> [!question] Problem 3
> A **double-Hamiltonian tour** in an undirected graph is a closed walk that visits every vertex exactly twice. Prove that it is NP-hard to decide whether a given graph has one.

The handout prints a solution as a model of a 10-point answer. Here is its idea, and the instructive mistake it warns about.

### A gadget that fails: a self-loop at every vertex

From **Hamiltonian cycle**, the first idea is to give every vertex a way to "visit twice in place": add a self-loop at each vertex. The (⇒) direction works: walk the Hamiltonian cycle and take the loop at every vertex, so each vertex appears twice.

The (⇐) direction fails, because a double-Hamiltonian tour does not have to use the loops. The **bowtie**, two triangles $x, a, b$ and $x, c, d$ sharing the vertex $x$, has no Hamiltonian cycle (any cycle through all five vertices would have to pass $x$ twice). But it has a double-Hamiltonian tour with no loops at all:
$$
x,\ a,\ b,\ a,\ b,\ x,\ c,\ d,\ c,\ d\ \ (\text{and back to } x).
$$
So the self-loop reduction turns a NO instance into a YES instance. (The handout gives its own counterexample in a figure; the bowtie is ours.) This is the uncooperative solution of §0: a solution of $Y$ that the gadget did not anticipate.

### A gadget that works: a triangle at every vertex

For every vertex $v$ of $G$, add two new vertices $v^\flat, v^\sharp$ and the three edges $vv^\flat$, $vv^\sharp$, $v^\flat v^\sharp$: a small triangle hanging from $v$. Call the result $H$; it has $3n$ vertices and $\lvert E\rvert + 3n$ edges.

**(⇒)** Walk the Hamiltonian cycle $v_1, \dots, v_n$ of $G$, and at each $v_i$ make the detour $v_i, v_i^\flat, v_i^\sharp, v_i^\flat, v_i^\sharp, v_i$ before moving on to $v_{i+1}$. Each $v_i$ is visited twice (entering and leaving its detour), and so is each of $v_i^\flat$ and $v_i^\sharp$.

**(⇐)** This is the careful part. Let $D$ be a double-Hamiltonian tour of $H$, and fix an original vertex $v$.

- $D$ visits $v$ exactly twice, which cuts $D$ into **two pieces**, each a walk from $v$ back to $v$ that does not pass through $v$ in between.
- $v^\flat$ and $v^\sharp$ touch the rest of $H$ only through $v$. So each piece either stays inside $\{v^\flat, v^\sharp\}$ or never enters it.
- $v^\flat$ and $v^\sharp$ must be visited, so one piece is a **detour into the triangle**. The rest of $H$ must be visited too, and it can only be in the other piece. So each original vertex has exactly one detour, and everything else of the tour is in its other piece.
- Cut out every detour, keeping one copy of each $v$. What is left is a closed walk that uses only edges of $G$ and visits each of the $n$ original vertices exactly once: a Hamiltonian cycle of $G$.

The handout also shows a larger gadget, with five vertices and eleven edges, in a figure; the triangle is enough for the proof.

> [!tip] Why the triangle works where the loop fails
> The triangle hangs off $v$ by $v$ alone, so visiting it costs one of $v$'s two visits. That forces every original vertex to spend exactly one visit on its gadget, leaving one visit for the tour through $G$: precisely a Hamiltonian cycle. The self-loop costs nothing extra, so it forces nothing.

## Checklist for your own NP-hardness proofs

1. **Direction:** from the known problem **to** the new one.
2. **Construction** from an arbitrary instance, with every small case covered; it never looks at a solution.
3. **Size** of what you built, and the words "polynomial time".
4. **(⇒)** build a solution of the new problem from one of the old.
5. **(⇐)** take an **arbitrary** solution of the new problem, tidy it up if needed (degree arguments, exchange steps, cut vertices), and extract a solution of the old one.
6. If numbers are involved, remember that they are written in binary: time polynomial in a number's **value** is not polynomial time.

Related: [[3-homework-and-exams/hw10-np-hardness|HW10]] · [[3-homework-and-exams/lab-12b|Lab 12b]] · [[2-algorithms/12-np-hardness-exercises|Chapter 12 exercises]] · [[concepts/hamiltonian-cycle|Hamiltonian cycle]] · [[concepts/independent-set|independent set]] · [[concepts/subset-sum|subset sum]]

### Sources for this page
The solutions to Problems 1 and 2 are the student's own (a draft of December 1, 2026, uploaded as a PDF; the same text is `workspace/hw11p1.md` in the course folder), re-derived and corrected as noted in the four "Changed from the draft" boxes. The handout is not in the course folder: the problem statements are paraphrased from the handout on the course website as read through a text-extraction tool, so the wording is ours. The handout does not say whether a path's length counts edges (taken as edges here) or whether the start vertex is "entered" (irrelevant here, since $\mathit{Damage}(s) = 0$). Problem 3's solution is the handout's, explained in our words; the bowtie counterexample is ours, since the handout's appears only in a figure. No official solutions had been posted. Checked by `tools/checks/hw11.py` (22 checks): each reduction is run on small instances and compared with an exhaustive search of both problems (1(a) on 195 graphs with 1–5 vertices, 1(b) on 848 graph-and-$k$ pairs with the repair step executed, 2(a) on 3,000 random subset-sum instances, Problem 3's triangle gadget on 33 graphs with 3–4 vertices), and every worked example on the page is recomputed, including the bowtie.
