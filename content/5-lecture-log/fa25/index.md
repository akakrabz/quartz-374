---
title: "Fall 2025 lectures (previous semester): NP-hardness, undecidability, the review day"
description: "Six days of Fall 2025 CS/ECE 374 A lectures, from the recordings' transcripts: the end of NP-hardness (CircuitSat, 3SAT, independent set, Hamiltonian cycle, subset sum, choosing a problem to reduce from), both undecidability lectures (diagonalization, the halting problem, reductions, Rice's theorem), and the review day on which the instructor worked the practice final that is this semester's Practice Final 2."
tags: [lecture, fall-2025]
---

The lecture recordings of the last weeks of **Fall 2025**, one page per day, in the same format as [[5-lecture-log/index|this semester's lecture log]]: the date, the topics in order, the examples worked, what the instructor said, and links to where this site explains each topic.

> [!warning] Why a previous semester is here
> This semester's lecture log stops at November 12, 2026: there are no transcripts after that. These recordings cover the same material from the following week to the end of term: the rest of NP-hardness, both undecidability lectures, and a review day that works through the practice final this semester calls **Practice Final 2**. The topics line up with this semester's calendar almost lecture for lecture:
> - Fall 2025's Nov 18 is this semester's Nov 17 (3SAT to independent set, vertex cover to Hamiltonian cycle).
> - Nov 20 is Nov 19 (subset sum, choosing a problem).
> - Dec 2 is Dec 1 (SelfReject and Halt).
> - Dec 4 is Dec 3 (reductions and Rice's theorem).
>
> Their announcements, due dates and exam dates are Fall 2025's and do not apply now.

> [!danger] Spoilers
> [[5-lecture-log/fa25/2025-12-09|Tue Dec 9]] solves [[3-homework-and-exams/final-practice-2|Practice Final 2]] in full. Take that test first.

## NP-hardness

| day | covered | worked | page |
|---|---|---|---|
| Thu Nov 13, 2025 | CircuitSat and SAT; NP by certificates and by nondeterminism; P ⊆ NP; NP-hard, NP-complete, Cook–Levin; how to prove NP-hardness; CNF and 3SAT | 3SAT → maximum independent set (construction) | [[5-lecture-log/fa25/2025-11-13\|Nov 13]] |
| Tue Nov 18, 2025 | the full 3SAT → independent set proof; the rubric's if-and-only-if (4 of 10 points); clique and vertex cover; Hamiltonian cycle | vertex cover → directed Hamiltonian cycle | [[5-lecture-log/fa25/2025-11-18\|Nov 18]] |
| Thu Nov 20, 2025 | subset sum; pseudo-polynomial time, weakly and strongly NP-hard; why NP-hardness matters; which problem to reduce from | vertex cover → subset sum; choosing a start for spanning trees with few leaves, dominating set, triangle-free set, happy students | [[5-lecture-log/fa25/2025-11-20\|Nov 20]] |

## Undecidability

| day | covered | worked | page |
|---|---|---|---|
| Tue Dec 2, 2025 | Post's correspondence problem; Accept, Reject, Halt, Diverge; acceptable and decidable; machines as strings; counting argument | SelfReject by diagonalization; Halt by reduction | [[5-lecture-log/fa25/2025-12-02\|Dec 2]] |
| Thu Dec 4, 2025 | Diverge is not acceptable; undecidability by reduction (time does not matter); Rice's theorem and its limits | NeverHalt, HaltSame, Rice's theorem with three applications | [[5-lecture-log/fa25/2025-12-04\|Dec 4]] |

## Review

| day | covered | worked | page |
|---|---|---|---|
| Tue Dec 9, 2025 | the final's format; read every problem first | all of the practice final = this semester's Practice Final 2 (in class and on video) | [[5-lecture-log/fa25/2025-12-09\|Dec 9]] |

## What the instructor said that still applies

| said on | about | what |
|---|---|---|
| [[5-lecture-log/fa25/2025-11-13\|Nov 13]] | NP-hardness | reduce the known problem **to** the new one; showing membership in NP is "say how you would convince somebody that the answer is yes" |
| [[5-lecture-log/fa25/2025-11-18\|Nov 18]] | grading | the if-and-only-if proof is 4 of the 10 points of an NP-hardness problem; the second half is proved as a contrapositive |
| [[5-lecture-log/fa25/2025-11-20\|Nov 20]] | choosing a reduction | reduce from the most restrictive problem, build the most special instance; 3SAT is the last resort |
| [[5-lecture-log/fa25/2025-12-04\|Dec 4]] | undecidability | name every machine; undecidability reductions need not be polynomial; Rice's theorem is about the language accepted, not the machine's behaviour |
| [[5-lecture-log/fa25/2025-12-09\|Dec 9]] | the exam | read all seven problems first; for "choose one", say which; define every dynamic-programming table entry in English; a recurrence with a dominating root is not $n^2\log n$ |

Related: [[5-lecture-log/index|this semester's lecture log]] · [[0-toolkit/10-final-review|the final review]] · [[2-algorithms/12-np-hardness|Chapter 12]] · [[1-models-of-computation/07-undecidability|Chapter 7 (undecidability)]]

### Sources for this page
The seven Fall 2025 lecture-recording transcripts in `Transcripts/fa25` (automatic transcripts, named by recording number), one per page above; the review day has two, the lecture and the instructor's video of the same afternoon. The date of each is worked out on its page.
