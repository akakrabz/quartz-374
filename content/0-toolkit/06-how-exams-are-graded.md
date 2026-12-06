---
title: "How exams are graded"
description: "Exam dates, scope, policies and cheat-sheet rules; the Midterm 1 and Midterm 2 formats; and a paraphrase of every standard rubric — induction, regular expressions and grammars, DFAs and NFAs, fooling sets, language transformations, diagonalization, reductions, Rice's theorem, recursive algorithms, dynamic programming, graph reductions and NP-hardness — with what loses points, the matching template and a worked problem for each."
tags: [toolkit, strings, regular, context-free, undecidability, algorithms, midterm-1, midterm-2]
aliases: ["rubrics", "grading rubrics", "exam rubrics", "exam format"]
---

*Toolkit · reference page · the course's standard rubrics, paraphrased — the course website is authoritative.*

> [!warning] A paraphrase, not the rubrics themselves
> Everything on this page paraphrases the CS/ECE 374 A (Fall 2026) course website: its exam schedule, the Midterm 1 practice exams and the standard grading rubrics. The course website is authoritative. Where this page disagrees with it, or with the instructions printed on an exam, they win.

## 1. All rubrics at a glance

Each standard rubric is out of 10 points.

| rubric | where the 10 points go | template | worked problem |
|---|---|---|---|
| [[#4-induction\|induction]] | 1 arbitrary object · 2 explicit strong hypothesis · 2 exhaustive cases · 1 base cases · 2 correct use of the hypothesis · 2 other details | [[0-toolkit/02-proof-templates#1-induction-on-strings\|string induction]] | [[problems/induction-on-a-recursive-string-function\|sorting a string]] |
| [[#5-regular-expressions-and-grammars\|regular expression or grammar]] | 2 syntax · 8 correctness on exams: −2 for one mistake, −4 for a few wrong strings, −8 for infinitely many | [[0-toolkit/02-proof-templates#2-writing-up-a-regular-expression-or-a-grammar\|write-up]] | [[problems/regular-expression-and-dfa-for-one-language\|01 exactly twice]] (b) |
| [[#6-dfas-and-nfas\|DFA or NFA]] | 2 unambiguous, complete description · 6 correctness on exams · 2 mnemonic state names | [[0-toolkit/02-proof-templates#5-describing-a-dfa\|describing a DFA]] | [[problems/regular-expression-and-dfa-for-one-language\|01 exactly twice]] (a) |
| [[#7-fooling-sets\|fooling set]] | 4 explicit infinite fooling set · 2 explicit suffix $z$ · 2 one of $xz$, $yz$ in $L$ · 2 the other not | [[0-toolkit/02-proof-templates#7-fooling-set-proof\|fooling set]] | [[problems/fooling-set-and-grammar-for-one-language\|fooling set and grammar]] (a) |
| [[#8-language-transformations\|language transformation]] | 2 formal description of $M'$ from an arbitrary DFA · 2 English explanation · 6 correctness: 1 states, 1 start, 1 accepting, 3 transitions | [[0-toolkit/02-proof-templates#9-language-transformation\|transformation]] | [[problems/two-language-transformations\|insert and delete a 1]] |
| [[#diagonalization\|diagonalization]] | 4 wrapper machine · 6 contradiction, 3 per case | [[0-toolkit/02-proof-templates#12-undecidability-by-diagonalization\|diagonalization]] | Theorem 6, [[1-models-of-computation/07-undecidability#75-self-haters-gonna-self-hate\|§7.5]] |
| [[#reduction\|reduction]] | 4 the reduction · 3 "if" · 3 "only if" | [[0-toolkit/02-proof-templates#13-undecidability-by-reduction\|reduction]] | [[problems/undecidability-by-reduction-and-by-rice\|AtLeastTwo]] (a) |
| [[#rices-theorem\|Rice's theorem]] | 4 a machine whose language has the property · 4 one whose language does not · 2 details, including the right variant | [[0-toolkit/02-proof-templates#14-undecidability-by-rices-theorem\|Rice]] | [[problems/undecidability-by-reduction-and-by-rice\|AtLeastTwo]] (b) |
| [[#11-recursive-algorithms\|recursive algorithm]] (divide and conquer, backtracking) | 3 English description of the problem the algorithm solves · 1 base cases · 2 the recursive subproblems · 2 using their results · 2 time: 1 recurrence + 1 solution | [[0-toolkit/02-proof-templates#18-writing-up-a-divide-and-conquer-algorithm\|divide and conquer]], [[0-toolkit/02-proof-templates#19-writing-up-a-backtracking-algorithm\|backtracking]] | [[2-algorithms/01-recursion#14-mergesort\|mergesort]], [[2-algorithms/02-backtracking#23-subset-sum\|subset sum]] |
| [[#12-dynamic-programming\|dynamic programming]] | 3 English description of the recursive function · 4 recurrence: 1 base cases + 3 recursive cases · 3 iterative details: 1 memoization structure, 1 evaluation order, 1 time | [[0-toolkit/02-proof-templates#20-writing-up-a-dynamic-program\|dynamic program]] | [[2-algorithms/03-dynamic-programming#37-edit-distance\|edit distance]] |
| [[#13-graph-reductions\|graph reduction]] | 3 the graph: 1 vertices, 1 edges (−½ without "directed"), 1 weights · 3 the problem on the graph: 1 high-level problem, 2 details · 2 the right algorithm as a black box · 2 time in the input's parameters | [[0-toolkit/02-proof-templates#22-solving-a-problem-by-graph-reduction\|graph reduction]] | [[2-algorithms/05-basic-graph-algorithms#57-graph-reductions-flood-fill\|flood fill]] |
| [[#14-np-hardness\|NP-hardness]] (final exam) | 1 a reasonable NP-hard problem $X$ to reduce from · 2 a structurally sound reduction: an arbitrary instance of $X$ in, an instance of $Y$ out, polynomial time · 2 correct (YES ↦ YES, NO ↦ NO) · 2 "only if": YES for $X$ gives YES for $Y$ · 2 "if": YES for the built $Y$ gives YES for $X$ · 1 "polynomial time" | [[2-algorithms/12-np-hardness#128-the-general-pattern\|the general pattern]] | [[2-algorithms/12-np-hardness#127-maximum-independent-set-from-3sat\|3SAT → independent set]] |

**On every problem** ([[#10-general-rules|§10]]): "clearly", "trivial" and "obviously" draw scrutiny; ambiguity is read unfavorably; an NFA where a DFA was asked earns half credit; $\varnothing$ or $\Sigma^*$ as a regular expression or grammar earns nothing; and any result from lecture, the lecture notes, labs or homework solutions may be used without proof.

## 2. Exams and cheat sheets

| exam | when | covers | cheat sheet |
|---|---|---|---|
| Midterm 1, "Models of computation" | Mon Sep 28, 2026 (done) | induction on strings and languages, regular languages and regular expressions, DFAs, NFAs, fooling sets, regular language transformations, context-free languages and grammars (Chapters 1–5); no Turing machines | one sheet |
| Midterm 2, "Algorithms" | Mon Nov 9, 2026, 7–9 pm (conflict exam Tue Nov 10) | Homeworks 5–9 plus the *interface* of the algorithms introduced on Nov 3 (Bellman–Ford, Floyd–Warshall): recursion, divide and conquer, backtracking, dynamic programming (including tree-shaped and on dags), graphs, whatever-first search (traversal, connectivity, reachability), depth-first search, topological sort, shortest paths — [[2-algorithms/index\|Algorithms]] Chapters 1–3, 5, 6, 8 and Floyd–Warshall from 9; not greedy algorithms, MSTs, flows or NP-hardness | one sheet |
| Final exam, "Everything" | Fri Dec 11, 2026, 8–11 am | everything, including Models Chapters 6–9 and NP-hardness (Algorithms Chapter 12), which are tested only here — review: [[0-toolkit/10-final-review\|the final exam review]] | two sheets |

A cheat sheet is a double-sided letter-size sheet (two single-sided sheets also count as one), and it must be **handwritten** by you, on paper.

**Exam policies** (course website): closed everything except the cheat sheet; each problem takes about 20 minutes and is "much closer in difficulty to lab problems than homework"; every algorithm needs a running time; a faster correct algorithm is worth more than a slower correct one, and a slower correct one more than a faster incorrect one; a greedy algorithm needs a formal proof of correctness or earns nothing; other proofs are needed only when a problem says ***prove*** or ***justify***; write English specifications (above all for dynamic programs), never code.

**Midterm 2's format**, from the Fall 2025 practice exams and exam: **5 problems in 120 minutes** — short answers (solve three recurrences; give the memoization structure, evaluation order and running time for a given recurrence; draw a small graph with stated properties or mark a search tree on a given one), then dynamic programming (often with a part (a): *show that the obvious greedy strategy fails*), divide and conquer, and graph reductions. Problem types, recipes, drills and a study plan: [[0-toolkit/08-review-algorithms|the Midterm 2 review]]. **The final's format** matches its three practice exams (the course says the real exam will): **7 problems in 180 minutes** — two true/false problems, a regular-language problem (DFA, regular expression, fooling set), an NP-hardness proof (a choice of two), and three algorithm problems (dynamic programming, graph reductions, recursion on trees); undecidability appears as true/false, multiple-choice or short-answer items. Types, worked practice tests and a plan: [[0-toolkit/10-final-review|the final exam review]].

## 3. The Midterm 1 format

Midterm 1's practice exams have **5 problems in 120 minutes**, one of each type below. Students may use **any result from lecture, the lecture notes, labs or homework solutions without proof** — cite it by name: "by Lemma 3.6", "by the product construction".

| problem type | what to hand in | template | rubric | worked problem |
|---|---|---|---|---|
| true/false, 10 parts | each answer with a one-sentence justification | — | — | sample items close every chapter page: [[1-models-of-computation/01-strings#summary\|Ch 1]], [[1-models-of-computation/02-regular-languages#summary\|2]], [[1-models-of-computation/03-finite-state-machines#summary\|3]], [[1-models-of-computation/04-nondeterministic-automata#summary\|4]], [[1-models-of-computation/05-context-free-languages#summary\|5]] |
| regular language transformations, two parts | for each, an automaton built from an arbitrary DFA for $L$ | [[0-toolkit/02-proof-templates#9-language-transformation\|transformation]] | [[#8-language-transformations\|§8]] | [[problems/two-language-transformations\|insert and delete a 1]] |
| induction on a recursively defined string function | a complete induction proof | [[0-toolkit/02-proof-templates#1-induction-on-strings\|string induction]] | [[#4-induction\|§4]] | [[problems/induction-on-a-recursive-string-function\|sorting a string]] |
| non-regularity plus a grammar for the same language | a fooling-set proof and a context-free grammar | [[0-toolkit/02-proof-templates#7-fooling-set-proof\|fooling set]], [[0-toolkit/02-proof-templates#2-writing-up-a-regular-expression-or-a-grammar\|write-up]] | [[#7-fooling-sets\|§7]], [[#5-regular-expressions-and-grammars\|§5]] | [[problems/fooling-set-and-grammar-for-one-language\|fooling set and grammar]] |
| a DFA plus a regular expression for the same language | both, with mnemonic state names; no proof needed | [[0-toolkit/02-proof-templates#5-describing-a-dfa\|describing a DFA]], [[0-toolkit/02-proof-templates#2-writing-up-a-regular-expression-or-a-grammar\|write-up]] | [[#6-dfas-and-nfas\|§6]], [[#5-regular-expressions-and-grammars\|§5]] | [[problems/regular-expression-and-dfa-for-one-language\|01 exactly twice]] |

## 4. Induction

| points | for |
|---|---|
| 1 | starting from an **arbitrary** object: "let $w$ be an arbitrary string" |
| 2 | an **explicit, strong** induction hypothesis — weak induction is discouraged |
| 2 | **exhaustive** cases: together they cover every object |
| 1 | the **base cases** |
| 2 | **correct use** of the induction hypothesis |
| 2 | the other details |

The wording ("an arbitrary object") fits every induction in the course — over strings, regular expressions, numbers or derivations. A proof that a grammar generates a language is two of them.

> [!trap] What loses points
> - A hypothesis that is never written down, or a weak one ("assume the claim for $x$; prove it for $ax$"). State it for **every** smaller object.
> - Applying the hypothesis to something that is not smaller than $w$ — or not saying why it is smaller.
> - Cases that miss strings: a definition with a case $w = abx$ needs base cases for $\varepsilon$ **and** for every single symbol.
> - Inducting on the wrong argument: concatenation takes its left argument apart, so the right one never gets smaller.
> - A step justified by "clearly" instead of by a definition, the hypothesis or a lemma.

**Templates:** [[0-toolkit/02-proof-templates#1-induction-on-strings|string induction]], [[0-toolkit/02-proof-templates#3-induction-on-regular-expressions|structural induction]], [[0-toolkit/02-proof-templates#10-proving-what-a-grammar-generates|what a grammar generates]] · **worked:** [[problems/induction-on-a-recursive-string-function|sorting a string]], [[problems/proving-what-a-grammar-generates|a grammar proof]] · **traps in context:** [[1-models-of-computation/01-strings#14-more-than-one-path-up-the-mountain|§1.4]], [[concepts/induction-on-strings|induction on strings]]

## 5. Regular expressions and grammars

| points | for |
|---|---|
| 2 | syntax |
| 8 | correctness (on exams) |

Exam deductions are twice the homework ones:

| mistake | homework | exam |
|---|---|---|
| one mistake — often a missing or extra $\varepsilon$ | −1 | −2 |
| a few wrong strings | −2 | −4 |
| infinitely many wrong strings | no correctness credit | no correctness credit: −8 |
| the answer $\varnothing$ or $\Sigma^*$ | no credit | no credit |

Homework answers must also explain each piece in English, and for a grammar, **every nonterminal** needs a self-contained description of its language. **Ambiguity is not penalized**: an ambiguous grammar that generates the right language earns full credit.

> [!trap] What loses points
> - $\varepsilon$, forgotten or let in by accident. Test it first.
> - Precedence: $\mathtt{1}\mathtt{0}^*$ is not $(\mathtt{10})^*$, and a misplaced star usually changes infinitely many strings.
> - Syntax that regular expressions do not have: $\cap$, complement, $\mathtt{0}^n$, a "plus" that means "one or more".
> - A union with a forgotten case, like a grammar for "not of the form $\mathtt{0}^n\mathtt{1}^n$" that misses every string containing `10` ([[1-models-of-computation/05-context-free-languages#designing-a-grammar|§5.4]], Example 2).
> - A nonterminal described by its role ("the middle part") instead of by its language.

**Template:** [[0-toolkit/02-proof-templates#2-writing-up-a-regular-expression-or-a-grammar|write-up]] · **worked:** [[problems/regular-expression-and-dfa-for-one-language|01 exactly twice]] (b), [[problems/fooling-set-and-grammar-for-one-language|fooling set and grammar]] (b), [[problems/state-elimination-by-hand|state elimination by hand]] · **traps in context:** [[1-models-of-computation/02-regular-languages#designing-a-regular-expression|§2.3]], [[1-models-of-computation/05-context-free-languages#designing-a-grammar|§5.4]]

## 6. DFAs and NFAs

| points | for |
|---|---|
| 2 | an **unambiguous, complete description**: a start arrow and double circles; say so if you leave out a trash (dump) state; a description in text gives the whole transition function; an NFA states its $\varepsilon$-transitions; a product construction describes each factor and the accepting states |
| 6 | correctness (on exams) |
| 2 | **mnemonic** state names |

**An NFA where a DFA was asked earns half credit.** The rubric has no line for minimality; a clear machine with a few extra states is better than a minimal one you cannot explain ([[1-models-of-computation/03-finite-state-machines#35-designing-dfas-dfas-are-algorithms|§3.5]]).

> [!trap] What loses points
> - Missing transitions and no sentence about a dump state: the machine is incomplete — or an NFA, which earns half credit.
> - States named $q_0, q_1, \dots$ with no meaning attached.
> - "Run both machines in parallel" with no description of the factors, the pairs and the accepting pairs.
> - Factors of a product that are not complete DFAs over the same alphabet: the union and the difference then lose strings.

**Templates:** [[0-toolkit/02-proof-templates#5-describing-a-dfa|describing a DFA]], [[0-toolkit/02-proof-templates#6-writing-up-a-product-construction|product construction]] · **worked:** [[problems/regular-expression-and-dfa-for-one-language|01 exactly twice]] (a), [[problems/a-product-construction-written-formally|a product, written formally]], [[problems/subset-construction-by-hand|subset construction by hand]] · **traps in context:** [[1-models-of-computation/03-finite-state-machines#32-formal-definitions|§3.2]], [[1-models-of-computation/03-finite-state-machines#36-the-product-construction|§3.6]]

## 7. Fooling sets

| points | for |
|---|---|
| 4 | an explicit **infinite** set that really is a fooling set — a finite set earns nothing |
| 2 | for arbitrary distinct $x, y\in F$: an explicit suffix $z$ |
| 2 | showing that one of $xz$ and $yz$ is in $L$ |
| 2 | showing that the other is not |

> [!trap] What loses points
> - One example pair instead of arbitrary distinct $x$ and $y$, written with parameters $i\ne j$.
> - "Assume $i<j$" without "without loss of generality" — or when the argument is not symmetric, because $z$ was built from $x$.
> - Only one half shown, or a half with no reason.
> - A set described by what it should do ("all the prefixes we need") instead of explicitly.
> - A suffix that depends on a DFA you are trying to rule out.

**Template:** [[0-toolkit/02-proof-templates#7-fooling-set-proof|fooling set]] · **worked:** [[problems/fooling-set-and-grammar-for-one-language|fooling set and grammar]] (a) · **traps in context:** [[1-models-of-computation/03-finite-state-machines#38-proving-a-language-is-not-regular|§3.8]], [[concepts/fooling-sets|fooling sets]]

## 8. Language transformations

| points | for |
|---|---|
| 2 | a **formal, complete description** of the new machine $M'$, built from an **arbitrary** DFA $M$ — say whether $M'$ is a DFA or an NFA, and give its $\varepsilon$-transitions |
| 2 | an **English explanation** of the states and of the accepting states |
| 6 | correctness: 1 for the states, 1 for the start state, 1 for the accepting states, 3 for the transitions |

Before handing in, run the construction on the edge cases the rubric names: $L = \varnothing$, $\{\varepsilon\}$, $\mathtt{1}^*$ and $\Sigma^*$.

> [!trap] What loses points
> - A construction for one particular DFA or language: the claim is about **every** regular $L$.
> - $\delta'$ left undefined for some state and symbol, or for $\varepsilon$.
> - The two kinds mixed up: $\{w \mid f(w)\in L\}$ simulates $M$ on $f(w)$; $\{f(w) \mid w\in L\}$ guesses $w$.
> - Complementing an NFA by swapping its accepting states.

**Template:** [[0-toolkit/02-proof-templates#9-language-transformation|transformation]] · **worked:** [[problems/two-language-transformations|insert and delete a 1]] · **traps in context:** [[1-models-of-computation/04-nondeterministic-automata#49-regular-language-transformations|§4.9]], [[concepts/language-transformations|language transformations]]

## 9. Undecidability

Chapters 6–9 are tested on the final exam only. An undecidability proof is graded with the rubric of its method.

### Diagonalization

| points | for |
|---|---|
| 4 | the wrapper machine, built from the hypothetical decider |
| 6 | the contradiction: 3 for each of the two cases |

### Reduction

| points | for |
|---|---|
| 4 | the reduction: the new decider and the machine $M'$ it writes down |
| 3 | "if": a yes-instance ($M$ accepts $w$) makes the new decider accept |
| 3 | "only if": a no-instance ($M$ rejects **or diverges**) makes it reject |

### Rice's theorem

| points | for |
|---|---|
| 4 | a machine whose language has the property |
| 4 | a machine whose language does not |
| 2 | the details, including the right variant of the theorem |

> [!trap] What loses points
> - **The wrong direction.** Deciding $L$ with the help of a decider for $\textsf{Halt}$ proves nothing; the hypothetical decider for $L$ must be the subroutine.
> - **Running $M'$.** The new decider only writes $\langle M'\rangle$ down; it must halt on every input.
> - **"Does not accept" read as "rejects".** It also means "diverges", and the "only if" case must cover both.
> - **Unnamed machines.** Name the hypothetical decider, the decider you build, $M$ and $M'$, and never write "it".
> - **Rice where it does not apply:** a behavior ($\textsf{ThisIsSparta}$), self-reference ($\textsf{RevAccept}$), a trivial property — or the wrong variant, such as a property of $\textsf{Halt}(M)$ treated as one of $\textsf{Accept}(M)$.
> - **Diagonalizing against the wrong machine.** The contradiction comes from running the machine built from the decider on its own encoding.

**Templates:** [[0-toolkit/02-proof-templates#12-undecidability-by-diagonalization|diagonalization]], [[0-toolkit/02-proof-templates#13-undecidability-by-reduction|reduction]], [[0-toolkit/02-proof-templates#14-undecidability-by-rices-theorem|Rice]] · **worked:** [[problems/undecidability-by-reduction-and-by-rice|AtLeastTwo]]; Theorem 6 in [[1-models-of-computation/07-undecidability#75-self-haters-gonna-self-hate|§7.5]] · **traps in context:** [[1-models-of-computation/07-undecidability#79-the-halting-problem-via-reduction|§7.9]], [[1-models-of-computation/07-undecidability#711-rices-theorem|§7.11]]

## 10. General rules

- **"Clearly", "trivial" and "obviously" draw scrutiny.** A grader reads the step they introduce more closely. Write the reason instead: a definition, the hypothesis, a lemma.
- **Ambiguity is read unfavorably.** When an answer can be read two ways, expect the reading that earns less: define every symbol, name every machine, label every edge. (An *ambiguous grammar* is a different thing, and costs nothing.)
- **An NFA where a DFA was asked earns half credit.**
- **$\varnothing$ or $\Sigma^*$ as a regular expression or grammar earns no credit.**
- **Cite instead of reproving.** Any result from lecture, the lecture notes, labs or homework solutions may be used without proof.
- **Cheat sheets are handwritten:** one double-sided letter sheet for a midterm, two for the final.

## 11. Recursive algorithms

One rubric covers **divide and conquer and backtracking** alike.

| points | for |
|---|---|
| 3 | a clear English description of **the problem the recursive algorithm solves** — needed whenever the algorithm solves a more general problem than the one asked, or relies on assumptions the problem did not state; an explanation of *how* the algorithm works does not count |
| 1 | the base case(s) |
| 2 | identifying or computing the recursive subproblems ("divide") |
| 2 | using the results of the recursive calls correctly ("conquer") |
| 2 | time analysis: 1 for the recurrence, 1 for its closed-form solution |

> [!trap] What loses points
> - **Describing the steps instead of the problem.** "Split the array in half and recurse" is the algorithm; the 3 points want "$\textsf{Count}(A[i..j])$ returns the number of inversions in $A[i..j]$".
> - **Solving a generalization silently.** If the recursion needs an extra parameter (a lower bound, a target sum, a flag), describe the generalized problem — that *is* the description.
> - **A recurrence without its solution**, or a solution without the recurrence: each is worth one point.

**Templates:** [[0-toolkit/02-proof-templates#18-writing-up-a-divide-and-conquer-algorithm|divide and conquer]], [[0-toolkit/02-proof-templates#19-writing-up-a-backtracking-algorithm|backtracking]] · **patterns:** [[concepts/divide-and-conquer|divide and conquer]], [[concepts/backtracking|backtracking]], [[concepts/recursion-trees|solving recurrences with recursion trees]] · **in context:** [[2-algorithms/01-recursion#16-the-pattern|§1.6]], [[2-algorithms/02-backtracking#24-the-general-pattern|§2.4]]

## 12. Dynamic programming

| points | for |
|---|---|
| 3 | a clear English description of **the recursive function**: +1 for saying which part of the input a subproblem looks at (a prefix, a suffix plus one value, an interval, a pair of prefixes, a subtree); +2, all or nothing, for a description that is explicit, self-contained and usable — named parameters, a value that depends only on them, no "current index" or "best so far", consistent with a correct recurrence. −1 for naming it a single letter, OPT or memo |
| 4 | the recurrence: 1 for the base cases (−½ per minor bug), 3 for the recursive cases (−1 per minor bug); −1½ for a greedy shortcut used without proof |
| 3 | iterative details: 1 for the memoization structure (an array — **hash tables earn nothing**), 1 for the evaluation order (say which loop is outer; label and direct the axes of a drawn table), 1 for the running time |

**Without a usable description, the recurrence and the iterative details earn nothing** — even perfect iterative pseudocode is worth 0 without it. Computing only the *value* of an optimal structure (not the structure itself) earns full credit unless the problem asks for the structure; iterative pseudocode is optional.

> [!trap] What loses points
> - **Describing the algorithm instead of the function** ("we fill the table left to right…").
> - **A description that depends on state**: "the best score so far", "the last element we took" — make it a parameter.
> - **An undescriptive name**: $\textsf{OPT}$, $\textsf{memo}$, $f$.
> - **A memo structure that is a hash table**, or an evaluation order that reads entries before they are filled.
> - **A bound in the wrong variables** — $O(n^2)$ for an $m \times n$ table.

**Template:** [[0-toolkit/02-proof-templates#20-writing-up-a-dynamic-program|dynamic program]] · **pattern:** [[concepts/dynamic-programming|dynamic programming]] · **in context:** [[2-algorithms/03-dynamic-programming#34-the-pattern-smart-recursion|§3.4]], [[2-algorithms/03-dynamic-programming#37-edit-distance|§3.7]]

## 13. Graph reductions

| points | for |
|---|---|
| 3 | **the graph**: 1 for the vertices, 1 for the edges (−½ for not saying "directed" when it is), 1 for weights, costs or labels if any — all as explicit functions of the input. A brute-force linear-time construction needs no separate algorithm; if the target time needs a cleverer construction, that algorithm is graded out of 5 by its own rubric and everything else is halved |
| 3 | **the problem on the graph**, stated explicitly: 1 for the high-level problem ("reachability", "shortest path"), 2 for the details — in which graph, from which vertex to which, and how the answer gives the original answer. Naming an algorithm is not a problem: "breadth-first search" earns nothing here |
| 2 | **the algorithm**, invoked as a black box: −1 for a slower algorithm than necessary (Dijkstra where breadth-first search works), −½ for a more specific one than necessary (breadth- or depth-first where whatever-first suffices), −1 for re-explaining a standard algorithm instead of calling it |
| 2 | **the running time in the input's parameters**, not just the $V$ and $E$ of the graph you built |

> [!trap] What loses points
> - **Modifying the algorithm instead of the input graph.** A clearly correct modified search gets full credit; anything less gets partial credit "only sparingly". Put the state in the vertices and call the search unchanged.
> - **"Try all paths with depth-first search and keep the best."** Every whatever-first search finds exactly one path to each reachable vertex, and a graph can have exponentially many simple paths.
> - **Vertices described vaguely** ("a vertex for each configuration") instead of as explicit tuples built from the input.
> - **$O(V+E)$ with no translation** into the input's size.

**Template:** [[0-toolkit/02-proof-templates#22-solving-a-problem-by-graph-reduction|graph reduction]] · **pattern:** [[concepts/graph-reductions|graph reductions]] · **in context:** [[2-algorithms/05-basic-graph-algorithms#57-graph-reductions-flood-fill|§5.7]], [[2-algorithms/05-basic-graph-algorithms-exercises|Chapter 5 exercises]] (5.11–5.19 are all in this format)

## 14. NP-hardness

Lectured from November 10 and tested on the final, not on Midterm 2. To prove a problem $Y$ NP-hard, reduce a known NP-hard problem $X$ **to** $Y$.

| points | for |
|---|---|
| 1 | **a reasonable NP-hard problem $X$** to reduce from — any NP-hard problem listed in the lecture notes (not $Y$ itself); one where a short, direct reduction is likely. If the problem names $X$, this point moves elsewhere |
| 2 | **a structurally sound reduction**: an algorithm that takes an **arbitrary instance of $X$ and nothing else**, builds an instance of $Y$, and runs in polynomial time. If this is wrong, nothing else earns credit |
| 2 | **a correct reduction**: it builds a YES instance of $Y$ exactly when it is given a YES instance of $X$ |
| 2 | **the "only if" proof**: every YES instance of $X$ becomes a YES instance of $Y$ |
| 2 | **the "if" proof**: if the instance of $Y$ the reduction built is a YES instance, the instance of $X$ was one |
| 1 | **the words "polynomial time"** — only if the reduction is correct |

A structurally sound but incorrect reduction with half of the proof right is worth at most 5. **A reduction in the wrong direction is worth at most 1.** Black-box reductions from optimization problems, as in Erickson's Chapter 12, are graded by the natural analogs. To prove NP-*completeness*: +1 for membership in NP (describe the certificate), and 1½ instead of 2 for each of the two proofs.

> [!trap] What loses points
> - **The wrong direction**: an algorithm for $Y$ built from one for the known problem proves nothing about $Y$.
> - **A reduction that only works for special instances of $X$**, or that looks at the answer (it may not know whether the instance is YES).
> - **Only one direction proved** — the "if" proof (a YES instance of $Y$ comes from a YES instance of $X$) is the one usually forgotten.
> - **No size count**: say how big the built instance is and why it is built in polynomial time.

**Template and examples:** [[2-algorithms/12-np-hardness#128-the-general-pattern|the general pattern]] · [[concepts/polynomial-time-reductions|polynomial-time reductions]] · [[concepts/np-hardness|NP-hardness]] · the same direction rule for undecidability: [[#reduction|§9]]

Related: [[0-toolkit/02-proof-templates|proof templates]] · [[0-toolkit/01-notation-and-conventions|notation and conventions]] · [[0-toolkit/03-the-big-picture|the big picture]]

### Sources for this page
Exam dates and scope, the cheat-sheet rules, the Midterm 1 format (from its practice exams), the Midterm 2 format (from the public Fall 2025 practice exams and exam) and the standard rubrics (including the recursive-algorithm, dynamic-programming, graph-reduction and NP-hardness rubrics of §11–14), the exam policies come from the CS/ECE 374 A (Fall 2026) course website and are paraphrased here; the website is authoritative. The "what loses points" lists collect the traps of the chapter and concept pages linked from each section.
