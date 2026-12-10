---
title: "NP-hardness reductions: triggers, graph moves and worked problems for the cheat sheet"
description: "Why an NP-hardness reduction changes the graph the way it does, for the final's cheat sheets: a six-step way to find the reduction, the trigger table (which wording points to which known problem), a table of graph moves with the sentence that proves each one safe, and eight worked problems from Labs 13a, 13b and 14a and Homework 11, each starting from why the unchanged graph fails."
tags: [toolkit, algorithms, complexity, final]
aliases: ["NP-hardness cheat sheet", "reduction triggers", "graph moves", "gadget moves"]
---

*Toolkit · the final, Fri Dec 11, 2026, 8–11 am · two double-sided **handwritten** sheets · this page is material for the NP-hardness part of a sheet · skeleton: [[0-toolkit/02-proof-templates#23-proving-a-problem-np-hard|NP-hardness template]] · rubric: [[0-toolkit/06-how-exams-are-graded#14-np-hardness|how exams are graded §14]] · the rest of the exam: [[0-toolkit/10-final-review|final review]]*

> [!abstract] In one breath
> On the practice finals and in Labs 13–14, the new problem is always a **known problem plus one extra condition**: an independent set *whose vertices have high degree*, a clique *on exactly half the vertices*, a cycle *through at least half*, a 3-coloring *that is balanced*. Feed the unchanged graph to the new problem and one direction of the proof breaks. The graph transformation is whatever repairs that direction without breaking the other. So do not try to invent a gadget. Find the direction that breaks, pick a move from §4 that repairs it, and write one sentence saying why the added pieces cannot be misused. That sentence is the "⟸" half of the proof.

## 1. Why the graph gets changed

A reduction takes an arbitrary instance $(G, k)$ of a known NP-hard problem and outputs an instance $H$ of the new problem **with the same answer**. The first thing to try is always $H = G$. It fails in one of two ways, and each has its own repair.

| what goes wrong with $H = G$ | which half breaks | repair |
|---|---|---|
| A real solution of the known problem does not meet the new problem's extra condition. | ⟹ | Add material that makes the condition **come for free**: more neighbours, more vertices, a second copy. |
| The new problem is laxer, so $G$ has solutions of the new problem that are not solutions of the known one. | ⟸ | Add material that makes those solutions **impossible** or not enough: dilute the graph, use up the slack. |

Whatever is added must be **inert**: it helps real solutions qualify and gives a cheater nothing. Saying why is the ⟸ proof.

> [!example] The smallest case of each
> - **⟹ breaks.** *High-degree independent set* (every chosen vertex needs degree at least $k$). In the path $a - b - c$ with $k = 2$, $\{a, c\}$ is an independent set, but both vertices have degree 1. Repair: give every vertex $k$ new neighbours of its own.
> - **⟸ breaks.** *Tonian cycle* (a cycle through at least half the vertices). A triangle with one extra vertex hanging off it has a cycle through 3 of its 4 vertices and no Hamiltonian cycle. Repair: add $n$ isolated vertices, so that "half of $H$" means "all of $G$".

## 2. Finding the reduction in the exam: six steps

> [!recipe] From the problem statement to the write-up
> 1. **What is a solution?** A set of vertices, a cycle or path, a coloring, a true/false assignment, a set of numbers. Pick the known problem whose solutions are the same kind of object (§3).
> 2. **Write one line:** new problem = known problem + *extra condition*. Underline the extra condition.
> 3. **Try $H = G$** on a graph with three or four vertices. Which half breaks, ⟹ or ⟸?
> 4. **Repair it with a move from §4.** If the condition involves a count ("half", "at least $k$", "balanced"), write the equation and solve for how many vertices to add.
> 5. **Ask what a cheater could do with the new pieces.** The answer must be "nothing", for a one-line reason: they are isolated, they have degree 1, there are no edges between the copies.
> 6. **Write it up:** the known problem; the construction; "polynomial time"; ⟹; ⟸.
>
> When the problem says "prove one of the following", choose the one whose extra condition is easier to make free, and write which one you chose.

> [!trap] What loses the most points
> - **Wrong direction.** The input of your reduction is an arbitrary instance of the **known** problem. "Given a graph with a figure eight …" earns nothing.
> - **Using the answer.** The construction sees only $G$ and $k$. It cannot mention "the independent set" or "the Hamiltonian cycle".
> - **Only one half.** Both ⟹ and ⟸ are graded, 2 points each out of 10.
> - **Forgetting to say "polynomial time".** That is 1 point for one sentence.
> - **Edge cases of $k$.** $k \le 1$ or $k > n$ usually has an immediate answer; say so in one clause.

## 3. Triggers: which known problem to reduce from

| the new problem talks about … | reduce from | because a solution is … |
|---|---|---|
| a cycle, path, tour, or a long cycle- or path-shaped subgraph; an order of all the vertices; "visits every / at least half" | **Hamiltonian cycle** or **path** (directed if the new graph is directed) | an ordering of the vertices |
| a set of $k$ vertices with **no** edges inside, or few; "as large as possible" | **Independent set** | a subset, wanted large |
| a set of vertices with **every** pair adjacent; "complete subgraph" | **Clique** | a subset, wanted large |
| a set of vertices that touches, covers or dominates everything; "as small as possible" | **Vertex cover** | a subset, wanted small |
| colors; splitting the vertices into 3 (or $k$) groups with a rule on each edge; the number three | **3Color** (or $k$Color) | a partition into groups |
| a yes/no choice for each item, with conditions of the form "at least one of these" | **3SAT** | a true/false assignment |
| numbers that must add up to a target; a budget from above and a goal from below | **Subset sum** (or Partition) | a subset of numbers |

Two tips from the lecture go with the table:
- Reduce from the **most restrictive** known problem that fits, because the reduction has to handle every instance of it.
- Build the **most special** instance of the new problem you like, because the instance is yours to design.

If nothing fits, 3SAT is the last resort. The table and both tips are in the Fall 2025 recording of the same lecture, [[5-lecture-log/fa25/2025-11-20|Nov 20, 2025]], and in the book, [[2-algorithms/12-np-hardness#1214-choosing-the-right-problem|§12.14]].

## 4. The moves, and the sentence that makes each one safe

| move | use it when the extra condition … | the sentence for the ⟸ proof | worked |
|---|---|---|---|
| **Same graph, new number** | is the mirror image of the known one | "$S$ is independent exactly when $V \setminus S$ is a vertex cover" ($k \to n - k$) | independent set ↔ vertex cover |
| **Complement graph** | swaps "adjacent" and "not adjacent" | "a clique of $\overline G$ is an independent set of $G$" | clique; [[3-homework-and-exams/final-practice-1#problem-4--np-hardness-choose-one\|clique partition]] |
| **Add isolated vertices** | counts against the size of the graph: "half", "balanced", "even" | "an isolated vertex is on no cycle, in no clique of two or more vertices, and on no edge" | §5 B, D, F; [[3-homework-and-exams/final-practice-3#problem-5--np-hardness-choose-one\|colorful vertex cover]] |
| **Add universal vertices** (joined to everything) | needs a bigger target, or allows one color too many | "a universal vertex can join any clique" · "no other vertex can have its color" | §5 B, E |
| **Disjoint copies** | asks for two of something, or for half | "there are no edges between the copies, so a cycle lies inside one copy" | §5 D, F; [[3-homework-and-exams/final-practice-1#problem-4--np-hardness-choose-one\|Hamiltonian bicycle]] |
| **Copies glued at one vertex** | asks for two pieces that touch in one place | "a cycle passes through the shared vertex only once, so it stays in one copy" | §5 C |
| **Complete join** (every vertex of one part to every vertex of the other) | asks for two solutions that must not mix | "two vertices on opposite sides are adjacent, so an independent set lies on one side" | [[3-homework-and-exams/final-practice-2#problem-3--np-hardness-choose-one\|two disjoint independent sets]] |
| **Decorate every vertex** (pendant vertices, a fan) | is local: a degree, a number of petals | "the pendant vertices have degree 1, so they are never chosen" | §5 A, H |
| **A gadget on every edge** (a new vertex, a path, a triangle) | changes the rule on an edge | a short case check on one gadget | §5 G; careful 5-coloring (Lab 14a) |
| **Split each vertex** into $v_{in} \to v_{out}$ | constrains how a cycle passes through a vertex | "the only edge out of $v_{in}$ goes to $v_{out}$" | [[3-homework-and-exams/final-practice-3#problem-5--np-hardness-choose-one\|rainbow Hamiltonian cycle]] |
| **One vertex joined to everything** | turns a path question into a cycle question | "delete the new vertex from the cycle and a Hamiltonian path of $G$ is left" | Hamiltonian path → cycle; heavy Hamiltonian cycle (Lab 13a #3) uses two such vertices $s, t$ and puts all the weight on the edge $st$ |
| **A clique of fillers** | allows slack ("more than half are independent") | "two clique vertices are adjacent, so at most one of them counts" | [[3-homework-and-exams/final-practice-2#problem-3--np-hardness-choose-one\|mostly independent set]] |

Two sentences are used in almost every proof:
- ⟹: "No new edge joins two vertices of $G$, so an independent set (a proper coloring) of $G$ is still one in $H$."
- ⟸: "Every edge of $G$ is an edge of $H$, so a solution of $H$ that lies inside $G$ is a solution of $G$."

## 5. Eight worked problems

Each problem is written the same way: the trigger, the extra condition, why $H = G$ fails, the repair, then the proof in the rubric's parts. A to F follow the official lab solutions; G and H are Homework 11.

### A. High-degree independent set (Lab 13b #2): decorate every vertex

> [!question] Problem
> Given a graph $G$ and an integer $k$, does $G$ contain an independent set of $k$ vertices, each of which has degree at least $k$ in $G$?

- **Trigger:** "independent set of $k$ vertices" → reduce from **IndependentSet**.
- **Extra condition:** every chosen vertex has degree at least $k$.
- **$H = G$ fails (⟹):** the path $a - b - c$, $k = 2$. $\{a, c\}$ is independent, but both have degree 1.
- **Repair:** raise every degree to at least $k$ without creating anything new to choose. New edges between old vertices would destroy independent sets, so the new neighbours must be new vertices, and they must be unusable themselves: give them degree 1.

> [!success] Reduction from IndependentSet
> Given $(G, k)$ with $2 \le k \le n$ (for $k \le 1$ or $k > n$ the answer is immediate): build $H$ from $G$ by attaching $k$ new pendant vertices to **every** vertex of $G$. Output $(H, k)$. $H$ has $n + nk$ vertices: polynomial time.
>
> **⟹** Let $S$ be an independent set of size $k$ in $G$. No new edge joins two vertices of $G$, so $S$ is independent in $H$, and each of its vertices has at least $k$ neighbours in $H$, its pendants.
>
> **⟸** Let $S$ be an independent set of $k$ vertices of $H$, each of degree at least $k$. The pendant vertices have degree $1 \lt k$, so $S \subseteq V$. Every edge of $G$ is an edge of $H$, so $S$ is independent in $G$. $\blacksquare$

### B. Half-clique (Lab 13b #3): pad, and solve for the counts

> [!question] Problem
> Given a graph with an even number of vertices, does it contain a complete subgraph on exactly half of its vertices?

- **Trigger:** "complete subgraph" → reduce from **Clique**.
- **Extra condition:** the target is no longer a free number $k$; it is tied to the size of the graph.
- **$H = G$ fails:** it asks about cliques of size $\frac n2$, not $k$. One edge plus two isolated vertices ($n = 4$) has a clique on half its vertices and none of size $k = 3$.
- **Repair: two knobs.** A **universal** vertex (joined to everything) raises the largest clique by 1 and the vertex count by 1. An **isolated** vertex raises only the vertex count. With $x$ universal and $z$ isolated vertices we need
$$
k + x = \tfrac12\,(n + x + z), \qquad\text{that is}\qquad x - z = n - 2k .
$$
Take $x = n - k$ and $z = k$: the target becomes $n$, and $H$ has $2n$ vertices.

> [!success] Reduction from Clique
> Given $(G, k)$ with $n \ge 2$ vertices and $1 \le k \le n$ (otherwise the answer is immediate): build $H$ by adding a set $X$ of $n - k$ new vertices, each joined to every vertex of $G$ and to every other vertex of $X$, and a set $Z$ of $k$ new isolated vertices. $H$ has $2n$ vertices: polynomial time.
>
> **⟹** If $K$ is a clique of size $k$ in $G$, then $K \cup X$ is a clique of size $k + (n - k) = n$ in $H$, half of its vertices.
>
> **⟸** Let $K'$ be a clique of $n$ vertices in $H$. It contains no vertex of $Z$ (an isolated vertex is in no clique of two or more vertices) and at most $n - k$ vertices of $X$, so at least $k$ of its vertices are in $V$. They are pairwise adjacent, and an edge of $H$ between two vertices of $V$ is an edge of $G$: a clique of size $k$ in $G$. $\blacksquare$

The official solution proves ⟸ by swapping missing vertices of $X$ into the clique one at a time; counting, as here, gives the same result. It also gives a second solution with three cases: $n \gt 2k$ (add $n - 2k$ universal vertices), $n = 2k$ (nothing), $n \lt 2k$ (add $2k - n$ isolated vertices).

### C. Figure eight (Lab 13b #1): two copies glued at one vertex

> [!question] Problem
> A *figure eight of size $\ell$* is two cycles of $\ell$ vertices each that share exactly one vertex ($2\ell - 1$ vertices in all). Given $G$ and $\ell$, does $G$ contain a figure eight of size at least $\ell$ as a subgraph?

- **Trigger:** a large cycle-shaped subgraph → reduce from **HamCycle** (undirected).
- **Extra condition:** two cycles instead of one, touching in exactly one vertex.
- **$H = G$ fails (⟹):** a 4-cycle has a Hamiltonian cycle and no figure eight of size 4, which would need 7 vertices.
- **Repair:** both cycles should be Hamiltonian cycles of $G$, so take two copies of $G$. They must share exactly one vertex, so glue the copies together at one vertex $u$.

> [!success] Reduction from HamCycle
> Given $G$ with $n$ vertices: pick any vertex $u$. Build $H$ from two copies of $G$ by merging the two copies of $u$ into one vertex. Output $(H, n)$. $H$ has $2n - 1$ vertices: polynomial time.
>
> **⟹** If $C$ is a Hamiltonian cycle of $G$, its two copies in $H$ are cycles of $n$ vertices each that share exactly $u$: a figure eight of size $n$.
>
> **⟸** Let $H$ contain a figure eight of size at least $n$. $H$ has only $2n - 1$ vertices, so its size is exactly $n$. The only vertex shared by the two copies is $u$, and a cycle passes through $u$ only once, so each cycle of the figure eight lies inside one copy. It has $n$ vertices and the copy has $n$ vertices, so it visits every vertex of the copy: a Hamiltonian cycle of $G$. $\blacksquare$

### D. Tonian cycle (Lab 13a #2): dilute with isolated vertices

> [!question] Problem
> A *tonian cycle* visits at least half of the vertices of the graph. Does a given undirected graph contain one?

- **Trigger:** a cycle through many vertices → reduce from **HamCycle**.
- **Extra condition:** none; the new problem is *laxer* ("half" instead of "all").
- **$H = G$ fails (⟸):** a triangle with one pendant vertex has a cycle through 3 of its 4 vertices and no Hamiltonian cycle.
- **Repair:** make "half of $H$" mean "all of $G$": double the number of vertices without adding any new way to build a cycle.

> [!success] Reduction from HamCycle
> Given $G$ with $n$ vertices: $H$ is $G$ plus $n$ new isolated vertices. Polynomial time.
>
> **⟹** A Hamiltonian cycle of $G$ visits $n$ of the $2n$ vertices of $H$: it is tonian.
>
> **⟸** A tonian cycle of $H$ visits at least $n$ vertices. An isolated vertex is on no cycle, so the cycle lies in $G$, and $G$ has only $n$ vertices: the cycle visits all of them. $\blacksquare$

The official solution also gives **two disjoint copies** of $G$: there are no edges between the copies, so a cycle lies inside one copy, which holds exactly half of the vertices.

### E. From 3Color to 4Color and $k$Color (Lab 13a #1): an apex uses up a color

> [!question] Problem
> 3Color is NP-hard. Prove that $k$Color is NP-hard for every $k \ge 3$.

- **Trigger:** colors → reduce from **3Color**.
- **Extra condition:** none; the new problem allows more colors, so it is laxer.
- **$H = G$ fails (⟸):** $K_4$ is 4-colorable and not 3-colorable.
- **Repair:** use up the extra colors. A vertex adjacent to every other vertex must have a color of its own.

> [!success] Reduction from 3Color
> Given $G$: build $H$ by adding $k - 3$ new vertices $a_1, \dots, a_{k-3}$, each joined to every other vertex of $H$, the other $a_i$ included. Polynomial time. (For $k = 4$ this is one **apex**.)
>
> **⟹** Take a proper 3-coloring of $G$ and give each $a_i$ a new color of its own. Every edge of $H$ is an edge of $G$ or has an $a_i$ at one end, so its endpoints differ.
>
> **⟸** Take a proper $k$-coloring of $H$. Each $a_i$ is adjacent to every other vertex, so it is the only vertex of its color. The vertices of $G$ therefore use only the other 3 colors, and every edge of $G$ is an edge of $H$: a proper 3-coloring of $G$. $\blacksquare$

### F. Balanced 3-coloring (Lab 14a #1): free vertices to even out the counts

> [!question] Problem
> A proper 3-coloring is *balanced* if each color is used on the same number of vertices. Does a given graph have a balanced 3-coloring?

- **Trigger:** colors → reduce from **3Color**.
- **Extra condition:** the three color classes have equal size.
- **$H = G$ fails (⟹):** the star with 5 leaves is 3-colorable, but the leaves must share the two colors the centre does not use, so the classes are never $2, 2, 2$.
- **Repair:** add vertices that can take any color, enough to top every class up to the same size.

> [!success] Reduction from 3Color
> Given $G$ with $n$ vertices: $H$ is $G$ plus $2n$ new isolated vertices. Polynomial time.
>
> **⟹** Take a proper 3-coloring of $G$ with $r$ red, $b$ blue and $g$ green vertices, $r + b + g = n$. Color $n - r$ of the new vertices red, $n - b$ blue and $n - g$ green; that is $3n - n = 2n$ vertices, all of them. Every color now appears $n$ times, and the new vertices have no edges, so the coloring is proper.
>
> **⟸** A balanced 3-coloring of $H$ is in particular a proper 3-coloring of $G$, because every edge of $G$ is an edge of $H$. $\blacksquare$

The official solution also gives **three disjoint copies** of $G$ with the colors rotated: red, blue, green in the first copy become blue, green, red in the second and green, red, blue in the third.

### G. Triangle-free set (Homework 11, 1(b)): a gadget on every edge

> [!question] Problem
> A set $S$ of vertices is *triangle-free* if no three of its vertices are pairwise adjacent. Given $G$ and $k$, is there a triangle-free set of $k$ vertices?

- **Trigger:** a large set of vertices avoiding a pattern → reduce from **IndependentSet**.
- **Extra condition:** the forbidden pattern is a triangle inside $S$, not an edge inside $S$: laxer.
- **$H = G$ fails (⟸):** the two ends of a single edge form a triangle-free set that is not independent.
- **Repair:** the rule on an edge changed, so put a gadget on **every edge**: turn each edge into a triangle. For each edge $uv$ add a new vertex $x_{uv}$ adjacent to $u$ and $v$. With $m$ edges the target becomes $k + m$.

**Proof idea.** ⟹: an independent set $S$ together with all $m$ new vertices is triangle-free, because a new vertex is only in the triangle of its own edge, and $S$ never holds both ends of an edge. ⟸: while a triangle-free set $T$ holds both ends $u, v$ of an edge, it cannot hold $x_{uv}$; swap $u$ out and $x_{uv}$ in. The size does not change, and at the end $T \cap V$ is independent with at least $(k + m) - m = k$ vertices. In full: [[3-homework-and-exams/hw11-more-np-hardness|Homework 11]], 1(b).

### H. Dandelion (Homework 11, 1(a)): a hub that only a long path can use

> [!question] Problem
> A *dandelion of length $\ell$* is a path of length $\ell$ with $\ell$ extra edges ("petals") attached to one end. Given $G$ and $\ell$, does $G$ contain a dandelion of length at least $\ell$?

- **Trigger:** a long path-shaped subgraph → reduce from **HamPath**.
- **Extra condition:** one end of the path needs $\ell$ petals.
- **$H = G$ fails (⟹):** a Hamiltonian path uses every vertex, so nothing is left for petals.
- **Repair:** add a hub $s$ adjacent to every vertex of $G$, and $n$ pendant vertices on $s$ to serve as petals. Output $(H, n)$.

**Proof idea.** ⟹: $s$ followed by the Hamiltonian path has length $n$, and the $n$ pendants are its petals. ⟸: the head of a dandelion of length at least $n$ has degree at least $n + 1$, and only $s$ has that degree; the rest of the path then lies in $G$ and must use all $n$ vertices. The degree count is the "inert" sentence here. In full: [[3-homework-and-exams/hw11-more-np-hardness|Homework 11]], 1(a).

## 6. To copy onto the sheet

> [!key] The NP-hardness corner of a cheat sheet
> **Proof.** To show $X$ is NP-hard: reduce a KNOWN problem **to** $X$. Input = an arbitrary instance of KNOWN. Parts: (1) "reduce from …"; (2) build $H$ from $(G, k)$ only; (3) polynomial time; (4) ⟹; (5) ⟸.
>
> **Finding it.** $X$ = KNOWN + extra condition. Try $H = G$ on a tiny graph.
> - ⟹ breaks (real solutions do not qualify): add things that make the condition free.
> - ⟸ breaks (fake solutions exist): add things that block them or dilute them.
> - The added things must be useless to a cheater. Say why: that is ⟸.
>
> **Triggers.**
> - cycle / path / tour / long subgraph → HamCycle, HamPath
> - $k$ vertices, no edges inside, large → IndependentSet
> - all pairs adjacent → Clique
> - touch or cover everything, small → VertexCover
> - colors, 3 groups → 3Color
> - yes/no choices, "at least one of" → 3SAT
> - numbers hitting a target → SubsetSum
>
> **Moves.**
> - isolated vertices: change only $\lvert V\rvert$ ("half", "balanced"). On no edge, cycle or clique.
> - universal vertex: clique $+1$; an apex eats one color.
> - 2 disjoint copies: "two of", "half". No edges between: a cycle stays in one copy.
> - copies glued at 1 vertex: two cycles sharing that vertex.
> - complete join: an independent set cannot use both sides.
> - $k$ pendants per vertex: degree $\ge k$ for free; pendants have degree 1.
> - complement: clique ↔ independent set. Same graph, $k \to n - k$: independent set ↔ vertex cover.
> - gadget on every edge (edge → triangle): when the forbidden pattern changes.
> - $v \to v_{in} \to v_{out}$: controls how a cycle passes a vertex.
> - one vertex joined to all: HamPath ↔ HamCycle.
>
> **Examples.**
> - HalfClique ← Clique: $+(n-k)$ universal, $+k$ isolated; clique of $n$ in $2n$.
> - HighDegreeIS ← IndSet: $k$ pendants on every vertex.
> - FigureEight ← HamCycle: 2 copies glued at $u$, $\ell = n$.
> - Tonian ← HamCycle: $+n$ isolated.
> - 4Color ← 3Color: apex.
> - Balanced3Color ← 3Color: $+2n$ isolated.
> - TriangleFree ← IndSet: a vertex on every edge, $k + m$.

If there is room for three reductions in full, copy **B** (padding, with the equation for the counts), **A** (decorating every vertex) and **C** (copies glued together). They start from three different known problems and use three different moves.

## Related

[[0-toolkit/10-final-review|Final review]] · [[0-toolkit/02-proof-templates#23-proving-a-problem-np-hard|NP-hardness template]] · [[3-homework-and-exams/hw10-np-hardness|Homework 10]] · [[3-homework-and-exams/hw11-more-np-hardness|Homework 11]] · the practice finals' NP-hardness problems: [[3-homework-and-exams/final-practice-1#problem-4--np-hardness-choose-one|test 1]], [[3-homework-and-exams/final-practice-2#problem-3--np-hardness-choose-one|test 2]], [[3-homework-and-exams/final-practice-3#problem-5--np-hardness-choose-one|test 3]] · [[concepts/np-hardness]] · [[concepts/independent-set]] · [[concepts/hamiltonian-cycle]] · [[concepts/graph-coloring]] · undecidability, the other post-midterm topic: [[0-toolkit/05-review-turing-machines-and-undecidability|review]]

### Sources for this page
The official solutions of Lab 13a (November 18), Lab 13b (November 20) and Lab 14a (December 2), CS/ECE 374 A Fall 2026, for problems A to F: the constructions are theirs, the "why $H = G$ fails" examples and the counting form of B's ⟸ proof are this site's. Homework 11 for G and H. The trigger table and the two tips: the Fall 2025 lecture of November 20, 2025 and *Algorithms* §12.14. Checked by `tools/checks/np_moves.py`: every reduction A to G, the path-to-cycle move, the complement and $n - k$ rules, on all graphs with up to 5 vertices (up to 4 for F and G, plus random graphs on 5 for F), and every "$H = G$ fails" example; H is checked by `tools/checks/hw11.py` and the practice-final reductions by `tools/checks/exams_final.py`.
