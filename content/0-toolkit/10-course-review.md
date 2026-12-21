---
title: "Review: the whole course"
description: "Cumulative review of CS/ECE 374 built on the course's three practice finals: the format, the seven problem types and where each is solved on this site, answer skeletons for every type, the patterns behind the true/false items, undecidability and NP-hardness in brief (which problem to reduce from, six gadgets from the practice tests), and what to put on two summary sheets."
tags: [toolkit, exam]
aliases: ["whole-course review", "final exam review", "final review", "10-final-review"]
---

*Scope: everything — both books as the course taught them, including Turing machines and undecidability (Models Chapters 6–9) and NP-hardness (Algorithms Chapter 12), which only the final tested · the worked practice tests: [[3-homework-and-exams/final-practice-1|test 1]] · [[3-homework-and-exams/final-practice-2|test 2]] · [[3-homework-and-exams/final-practice-3|test 3]] · the half-course reviews: [[0-toolkit/04-review-regular-and-context-free|Ch 1–5]] · [[0-toolkit/05-review-turing-machines-and-undecidability|Ch 6–9]] · [[0-toolkit/08-review-algorithms|algorithms]]*

> [!recipe] How to use this page
> Read §1 and §2 once: they say what the cumulative exam looked like and which seven kinds of problem it is made of. Then take the three practice finals, each timed (three hours) and graded with the worked solutions, and between them read the sections of this page for the types you lost points on. §3 is what each answer must contain; §4–§6 are the facts behind the short items; §7 is what to copy onto summary sheets.

## 1. The format

> [!info] What the course said about the final
> - **Format:** seven questions in 180 minutes, matching the practice exams.
> - **Materials:** two double-sided letter-size cheat sheets written **by hand**; no electronic devices; otherwise closed everything.
> - **Scope:** "Everything", including "a few (true/false, multiple-choice, or short-answer) questions about undecidability", with the optional Homework 12 as practice.
> - **Rules that cost points:** every algorithm needs a running time; English specifications, "especially for dynamic programming"; no code; greedy algorithms need formal proofs even on exams. The rubrics: [[0-toolkit/06-how-exams-are-graded|how exams are graded]].

The last third of the course: Karp reductions and independent set; NP-hardness, SAT and 3SAT; 3SAT to independent set and to 3-coloring, and vertex cover to Hamiltonian cycle; vertex cover to subset sum and how to choose a problem to reduce from; undecidability: Turing machines, $\textsf{SelfReject}$ and $\textsf{Halt}$; reductions and Rice's theorem. Lecture by lecture: [[5-lecture-log/index|Lectures, day by day]]. The Fall 2026 transcripts stop at Nov 12; the same lectures from Fall 2025 are in [[5-lecture-log/fa25/index|the Fall 2025 lectures]]: NP-hardness through subset sum, both undecidability lectures, and a review day that works Practice Final 2 (take it first).

## 2. What the three practice finals ask

Every practice final has the same shape: **two true/false problems** (ten items each), **one regular-language problem**, **one NP-hardness proof** (choose one of two), and **three algorithm problems** (dynamic programming, graph reductions, recursion on trees). The table puts all 21 problems in seven types:

| type | test 1 | test 2 | test 3 | rubric | to review |
|---|---|---|---|---|---|
| true/false: languages, P, NP, reductions | 1 | 7 | 1 | — | §4 |
| true/false: recurrences, graphs, memoization, an undecidability reduction | 2 | 6 | 2 | — | §4, §5 |
| regular languages: DFA or NFA, regular expression, fooling set | 7 | 1 | 7 | [[0-toolkit/06-how-exams-are-graded#6-dfas-and-nfas\|DFA]] · [[0-toolkit/06-how-exams-are-graded#7-fooling-sets\|fooling set]] | [[0-toolkit/04-review-regular-and-context-free\|review Ch 1–5]] |
| NP-hardness (one of two) | 4 | 3 | 5 | [[0-toolkit/06-how-exams-are-graded#14-np-hardness\|§14]] | §6, [[2-algorithms/12-np-hardness\|Chapter 12]] |
| dynamic programming | 6 | 4 | 4 | [[0-toolkit/06-how-exams-are-graded#12-dynamic-programming\|§12]] | [[0-toolkit/08-review-algorithms#4-chapter-3--dynamic-programming\|review §4]] |
| graph reduction | 5 | 2 | 3, 6 | [[0-toolkit/06-how-exams-are-graded#13-graph-reductions\|§13]] | [[0-toolkit/08-review-algorithms#8-graph-reduction-tricks\|review §8]] |
| recursion on a tree | 3 | 5 | — | [[0-toolkit/06-how-exams-are-graded#11-recursive-algorithms\|§11]] | [[concepts/dynamic-programming-on-trees]] |

What the problems were, one line each:

| | test 1 | test 2 | test 3 |
|---|---|---|---|
| regular | mod-3 DFA; three different counts (fooling set) | first run = number of runs (fooling set); even number of odd runs = even length | every 0 followed by 1 (DFA, regex); increasing runs (fooling set) |
| NP-hard | Hamiltonian bicycle (two copies) · clique partition of size 3 (complement) | mostly independent set (clique of fillers) · two disjoint independent sets (join) | colorful vertex cover (blue fillers) · rainbow Hamiltonian cycle (split vertices) |
| DP | Vankin's Mile; palindromic Niknav (four indices) | longest palindromic and double-palindromic subsequence | best domino tiling of a $2\times n$ grid |
| graphs | shortest walk with no repeated vertex or edge color | two tokens in lockstep (graph of pairs) | is a DFA's language infinite; uphill-then-downhill hike (dag) |
| trees | count AVL-balanced vertices | largest complete subtree | — |

**Undecidability** appears only inside the true/false problems (test 1, 2(b); test 2, 6(b); and the language items). **Context-free grammars and Turing-machine design** do not appear in any of the three tests; they are still fair game, so keep the [[0-toolkit/02-proof-templates#2-writing-up-a-regular-expression-or-a-grammar|grammar template]] on your sheet.

## 3. What each answer must contain

The full templates are on [[0-toolkit/02-proof-templates|proof templates]]; here is the minimum for each type, with the place it is worked on a practice final.

> [!template] Dynamic program ([[0-toolkit/02-proof-templates#20-writing-up-a-dynamic-program|template]] · e.g. [[3-homework-and-exams/final-practice-3#problem-4--the-best-domino-tiling|domino tiling]])
> 1. **The function in English**, with every parameter, and the call that answers the question: "$\textsf{Best}(i)$ = the largest value of a tiling of columns $i$ to $n$; we need $\textsf{Best}(1)$."
> 2. **The recurrence**, with base cases.
> 3. **The memoization structure** (an array with index ranges), **the evaluation order** (which loop is outer, which way each index runs), **the running time**.

> [!template] Graph reduction ([[0-toolkit/02-proof-templates#22-solving-a-problem-by-graph-reduction|template]] · e.g. [[3-homework-and-exams/final-practice-1#problem-5--shortest-walks-that-never-repeat-a-color|colored walks]])
> 1. **The vertices** as explicit tuples built from the input, and **the edges** (direction, weights).
> 2. **The problem** on this graph (reachability, shortest path, longest path in a dag, …) and how its answer answers the question.
> 3. **The algorithm**, as a black box from the course; **the time** in terms of the input's size.

> [!template] NP-hardness ([[0-toolkit/02-proof-templates#23-proving-a-problem-np-hard|template]] · e.g. [[3-homework-and-exams/final-practice-2#problem-3--np-hardness-choose-one|independent-set variants]])
> 1. "I reduce from $X$", a problem the lectures proved NP-hard.
> 2. **The reduction:** given an *arbitrary* instance of $X$, build an instance of the new problem. Say it takes polynomial time.
> 3. **⟹** A yes-instance of $X$ becomes a yes-instance: build the solution.
> 4. **⟸** If the built instance is a yes-instance, so was the original: start from an **arbitrary** solution of the built instance, however badly it uses your gadgets.

> [!template] Recursive algorithm on a tree ([[0-toolkit/02-proof-templates#17-proving-a-recursive-algorithm-correct|template]] · e.g. [[3-homework-and-exams/final-practice-1#problem-3--counting-avl-balanced-vertices|AVL count]])
> What the function returns *for its argument* (often a pair: the value you need and the value the parent needs), the base case, the recursive case, the time. Never recompute a subtree quantity at every ancestor.

> [!template] Regular languages ([[0-toolkit/02-proof-templates#5-describing-a-dfa|DFA]] · [[0-toolkit/02-proof-templates#7-fooling-set-proof|fooling set]])
> **DFA:** states with names that say what each remembers, start state, accepting states, a transition table. **Fooling set:** an infinite set $F$; for **arbitrary distinct** $x, y\in F$, one suffix $z$ with $xz\in L$ and $yz\notin L$, both claims justified; conclude "so $L$ is not regular".

## 4. The true/false items: patterns that recur

Each test opens with two problems of ten items. The same facts come back in new wording:

| the item looks like | the fact | seen in |
|---|---|---|
| "for **every** $L$ …" | one counterexample: $\varnothing$, $\{\varepsilon\}$, $\mathtt{0}^*$, $\{\mathtt{0}^n\mathtt{1}^n\}$, or a non-acceptable language | test 1 1(a), test 2 7(a) |
| "for **at least one** $L$ …" | one example, often the same ones | test 3 1(a) |
| $\{\langle M\rangle \mid M \text{ accepts / decides } L\}$ undecidable | Rice for an acceptable $L$; but if no machine accepts (decides) $L$, the set is $\varnothing$, which is decidable | tests 1, 2, 3 |
| "$L$ is regular or NP-hard", "finite or NP-hard" | false: $\{\mathtt{0}^n\mathtt{1}^n\}$ or $\mathtt{0}^*$ — in P, so not NP-hard if P ≠ NP | tests 1, 2, 3 |
| infinite fooling set | ⟺ not regular; every regular language is in P | tests 1, 2, 3 |
| decidable languages and complement or star | closed under both | tests 1, 2, 3 |
| a reduction from $A$ to $B$ | easiness flows $B\to A$, hardness $A\to B$; it transforms inputs, so it says nothing about $A\cap B$ or $A\subseteq B$ | tests 2, 3 |
| a problem in P reduces to … | every non-trivial language; "would imply P = NP" only if NP-hard reduces to P | tests 1, 3 |
| a recurrence "implies $O(f)$" | compare level sums; a loose upper bound is still true | tests 1, 2, 3 |
| "memoize, filling by increasing $i$ (and $j$)" | list the entries read; arrows both ways, or a cycle of calls, means no order works | tests 1, 2, 3 |
| dags, searches, spanning trees | every dag has a source and a sink (maybe several); DFS does not enumerate paths; a disconnected graph has no spanning tree | tests 2, 3 |
| a professor's undecidability reduction | the halt/hang table of §5 | tests 1, 2 |

More to practise: [[0-toolkit/05-review-turing-machines-and-undecidability#7-true-or-false-twelve-to-practice|twelve true/false items on Ch 6–9]] · [[0-toolkit/08-review-algorithms#10-short-answer-drill|the algorithms short-answer drill]].

## 5. Undecidability in brief

> [!key] Checking a reduction in two minutes
> The professor builds a machine $M'$ from $\langle M, w\rangle$ and feeds it to a decider for the target language. Fill in a table: **what does $M'$ do on each relevant input if $M$ halts on $w$, and if $M$ hangs?** Then every item is a lookup.
> - "Hangs" is not "rejects": a machine that runs forever on $x$ neither accepts nor rejects $x$.
> - A correct reduction makes $M'$ land **inside** the target language in one case and **outside** it in the other. Test 1's $\textsf{AuroraBorealis}$ is outside in both cases (wrong); test 2's $\textsf{WaddleAway}$ runs $M$ first on every input and is correct.
> - "Could Rice's theorem prove it instead?" Yes exactly when membership depends only on $\textsf{Accept}(M)$ and the property is non-trivial (some machine has it, some does not). "Accepts $\mathtt{GRAPES}$ but **rejects** $\mathtt{LEMONADE}$" talks about rejecting, which is not a property of the accepted language; Homework 12's problems are chosen so that Rice does not apply.

The method and its traps: [[1-models-of-computation/07-undecidability|Chapter 7]] · [[concepts/undecidability-reductions]] · [[concepts/rices-theorem]] · [[problems/undecidability-by-reduction-and-by-rice|a worked problem both ways]] · [[0-toolkit/06-how-exams-are-graded#9-undecidability|how it is graded]].

## 6. NP-hardness in brief

> [!key] Which problem to reduce from
> | the new problem is about … | reduce from |
> |---|---|
> | a cycle or path through every vertex | Hamiltonian cycle or path (directed or undirected) |
> | a set of vertices with no (or few) edges inside | independent set |
> | a set of vertices touching every edge | vertex cover |
> | splitting vertices into $k$ groups with a pairwise rule | 3-coloring |
> | numbers that must add up to a target | subset sum |
> | true/false choices under constraints | 3SAT |

> [!example] Six gadgets from the practice finals
> - **Two disjoint copies** — when the new problem wants two of something ([[3-homework-and-exams/final-practice-1#problem-4--np-hardness-choose-one|Hamiltonian bicycle]]).
> - **The complement graph** — cliques ⟷ independent sets ([[3-homework-and-exams/final-practice-1#problem-4--np-hardness-choose-one|clique partition]]).
> - **A clique of fillers** — vertices you can add that never count as independent ([[3-homework-and-exams/final-practice-2#problem-3--np-hardness-choose-one|mostly independent sets]]).
> - **A join to new vertices** — an extra solution that cannot mix with $G$ ([[3-homework-and-exams/final-practice-2#problem-3--np-hardness-choose-one|two disjoint independent sets]]).
> - **Isolated fillers** — satisfy a counting or color condition for free ([[3-homework-and-exams/final-practice-3#problem-5--np-hardness-choose-one|colorful vertex cover]]).
> - **Splitting each vertex into in and out** — force a pattern on every Hamiltonian cycle ([[3-homework-and-exams/final-practice-3#problem-5--np-hardness-choose-one|rainbow Hamiltonian cycle]]).
>
> Before writing the "⟸" direction, try your reduction on a tiny graph: two copies of $G$ do **not** work for two disjoint independent sets, and a mostly independent set with no gadget needs only half as many independent vertices.

**If the graph transformations are the confusing part**, read [[0-toolkit/11-np-hardness-moves|NP-hardness: triggers and graph moves]] first: it starts each reduction from why the unchanged graph fails, lists the standard moves, and works the problems of Labs 13a, 13b and 14a.

Worked in full elsewhere: [[3-homework-and-exams/hw10-np-hardness|HW10]] · [[3-homework-and-exams/hw11-more-np-hardness|HW11]] (with a section for a first NP-hardness proof) · [[3-homework-and-exams/lab-12b|Lab 12b]] · [[2-algorithms/12-np-hardness-exercises|Chapter 12 exercises]] · [[concepts/np-hardness]].

## 7. What to put on the two cheat sheets

Copying is the review: write the sheets by hand from the pages below, and leave off what you already know cold.

- **Sheet 1 — models of computation.** Closure properties and the class picture ([[0-toolkit/03-the-big-picture|big picture]]); the fooling-set skeleton and three fooling sets you have used; DFA and product-construction skeletons; the undecidability table of §5, Rice's conditions with the witnesses $M_{\textsf{Accept}}$ and $M_{\textsf{Reject}}$, and the standard undecidable languages ([[0-toolkit/05-review-turing-machines-and-undecidability#9-what-to-put-on-your-cheat-sheet|the Ch 6–9 list]]).
- **Sheet 2 — algorithms.** The recurrence cases and a few solved ones; the dynamic-programming write-up skeleton and the common subproblem shapes; which graph algorithm when, with running times; the graph-reduction skeleton ([[0-toolkit/09-algorithms-cheat-sheet|the algorithms cheat sheet]] already condenses all of this, and [[0-toolkit/08-review-algorithms#11-what-to-put-on-your-cheat-sheet|its list]]); then the NP-hardness skeleton, the problems to reduce from, and the six gadgets of §6; a ready block for this corner of the sheet is in [[0-toolkit/11-np-hardness-moves#6-to-copy-onto-the-sheet|triggers and graph moves §6]].

### Sources for this page
Course website pages for CS/ECE 374 A, Fall 2026 (announcements, exams, exam policies and calendar), read on Dec 5, 2026: the format, cheat-sheet and device rules, the undecidability announcement and the lecture topics are taken from there. The problem types are read off the three practice finals; their solutions are this site's own and are checked by a script.
