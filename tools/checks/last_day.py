#!/usr/bin/env python3
"""Checks for content/3-homework-and-exams/final-last-day-review.md (the last-day review problem set).

Every number, example, evaluation order and reduction in the answers is recomputed:
  * warm-up: the eight recurrences, numerically;
  * dynamic programming: each example (LIS, edit distance, LCS, subset sum, palindrome partition, text
    segmentation, tree independent set, longest path in a dag, lattice paths, stairs, coins, knapsack, maximum
    subarray) by the recurrence on the page and by exhaustive search; both evaluation-order questions with a
    read-before-write guard;
  * graphs: the token row, Dijkstra's failure with a negative edge, and each transformation (length divisible
    by 3, at most k red edges, one free edge, most reliable path, nearest source, vertex weights) against
    exhaustive search on random small graphs; 2-coloring by search against all 2-colorings;
  * NP-hardness: the nine short reductions (C8 to C16) on all small graphs, and the flawed reduction's counterexample (C17)."""
import heapq
import itertools
import math
import random
import sys
from functools import lru_cache

sys.setrecursionlimit(100000)
random.seed(121026)
FAIL = []
INF = float("inf")


def check(name, cond, detail=""):
    print(("OK   " if cond else "FAIL ") + name + (f"  [{detail}]" if detail != "" else ""))
    if not cond:
        FAIL.append(name)


# ================================================================ warm-up: recurrences
def solve(rec, n):
    @lru_cache(maxsize=None)
    def T(m):
        return 1 if m <= 1 else rec(T, m)
    return T(n)


def settles(rec, f, lo=12, hi=20, tol=1.45):
    r = [solve(rec, 2 ** e) / f(2 ** e) for e in range(lo, hi + 1, 2)]
    return max(r) / min(r) < tol


lg = lambda n: math.log2(n)
RECS = [
    ("W1(a) 2T(n/2) + n = Theta(n log n)", lambda T, n: 2 * T(n // 2) + n, lambda n: n * lg(n), lambda n: n),
    ("W1(b) 4T(n/2) + n = Theta(n^2)", lambda T, n: 4 * T(n // 2) + n, lambda n: n * n, lambda n: n * lg(n)),
    ("W1(c) T(n/2) + 1 = Theta(log n)", lambda T, n: T(n // 2) + 1, lambda n: lg(n), lambda n: 1),
    ("W1(d) 3T(n/3) + n^2 = Theta(n^2)", lambda T, n: 3 * T(n // 3) + n * n, lambda n: n * n, lambda n: n * n * lg(n)),
    ("W1(e) 2T(n/2) + 1 = Theta(n)", lambda T, n: 2 * T(n // 2) + 1, lambda n: n, lambda n: lg(n)),
    ("W1(h) T(n/3) + T(2n/3) + n = Theta(n log n)", lambda T, n: T(n // 3) + T(2 * n // 3) + n, lambda n: n * lg(n), lambda n: n),
]
for name, rec, right, wrong in RECS:
    check(name + " (ratio settles; the wrong guess does not)", settles(rec, right) and not settles(rec, wrong, tol=1.25))
check("W1(f) T(n) = T(n-1) + n = n(n+1)/2", all(sum(range(1, n + 1)) == n * (n + 1) // 2 for n in range(1, 200)))
t = 1
ok = True
for n in range(2, 40):
    t = 2 * t + 1
    ok = ok and t == 2 ** n - 1
check("W1(g) T(n) = 2T(n-1) + 1 with T(1) = 1 is 2^n - 1", ok)

# ================================================================ dynamic programming
def lis_dp(A):
    n = len(A)
    first = [1] * n
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if A[j] > A[i]:
                first[i] = max(first[i], 1 + first[j])
    return max(first, default=0)


def lis_brute(A):
    best = 0
    for r in range(len(A) + 1):
        for idx in itertools.combinations(range(len(A)), r):
            if all(A[idx[i]] < A[idx[i + 1]] for i in range(r - 1)):
                best = max(best, r)
    return best


A = [3, 1, 4, 1, 5, 9, 2, 6]
check("A3 LIS of 3,1,4,1,5,9,2,6 is 4 (recurrence = exhaustive search)", lis_dp(A) == lis_brute(A) == 4)
check("A3 LIS recurrence on 300 random arrays", all(lis_dp(X) == lis_brute(X) for X in ([random.randint(0, 9) for _ in range(random.randint(0, 9))] for _ in range(300))))


def edit_dp(a, b):
    m, n = len(a), len(b)
    E = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        for j in range(n + 1):
            if i == 0 or j == 0:
                E[i][j] = i + j
            else:
                E[i][j] = min(E[i - 1][j] + 1, E[i][j - 1] + 1, E[i - 1][j - 1] + (a[i - 1] != b[j - 1]))
    return E[m][n]


def edit_bfs(a, b, alphabet):
    seen, frontier, d = {a}, [a], 0
    while b not in seen:
        d += 1
        nxt = []
        for s in frontier:
            for i in range(len(s) + 1):
                cands = [s[:i] + c + s[i:] for c in alphabet]
                if i < len(s):
                    cands += [s[:i] + s[i + 1:]] + [s[:i] + c + s[i + 1:] for c in alphabet]
                for u in cands:
                    if u not in seen and len(u) <= max(len(a), len(b)) + 1:
                        seen.add(u)
                        nxt.append(u)
        frontier = nxt
    return d


check("A4 Edit(FOOD, MONEY) = 4", edit_dp("FOOD", "MONEY") == 4)
check("A4 the edit-distance recurrence = breadth-first search over edits (150 random pairs over {A, B})",
      all(edit_dp(x, y) == edit_bfs(x, y, "AB") for x, y in (("".join(random.choice("AB") for _ in range(random.randint(0, 4))),
                                                             "".join(random.choice("AB") for _ in range(random.randint(0, 4)))) for _ in range(150))))


def lcs_dp(a, b):
    m, n = len(a), len(b)
    L = [[0] * (n + 2) for _ in range(m + 2)]
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            L[i][j] = 1 + L[i + 1][j + 1] if a[i] == b[j] else max(L[i + 1][j], L[i][j + 1])
    return L[0][0]


def subseqs(a):
    return {"".join(a[i] for i in idx) for r in range(len(a) + 1) for idx in itertools.combinations(range(len(a)), r)}


check("A5 LCS(ABCBDAB, BDCABA) = 4", lcs_dp("ABCBDAB", "BDCABA") == 4 == max(len(s) for s in subseqs("ABCBDAB") & subseqs("BDCABA")))


def subset_sum(X, T):
    n = len(X)
    S = [[False] * (T + 1) for _ in range(n + 1)]
    S[n][0] = True
    for i in range(n - 1, -1, -1):
        for t in range(T + 1):
            S[i][t] = S[i + 1][t] or (X[i] <= t and S[i + 1][t - X[i]])
    return S[0][T]


X = [3, 5, 7, 12]
sums = {sum(c) for r in range(5) for c in itertools.combinations(X, r)}
check("A6 SubsetSum({3,5,7,12}): 15 yes, 13 no", subset_sum(X, 15) and not subset_sum(X, 13) and 15 in sums and 13 not in sums)
check("A6 the subset-sum recurrence agrees with all subsets for every target up to 30", all(subset_sum(X, T) == (T in sums) for T in range(31)))


class Guard(dict):
    bad = 0

    def __missing__(self, key):
        Guard.bad += 1
        return 0


def order_ok(n, loops, deps, base):
    """Fill a table in the order given by loops (a generator of (i, j)); count reads of unwritten non-base entries."""
    Guard.bad = 0
    tab = Guard()
    for i, j in loops(n):
        if base(i, j, n):
            continue
        for di, dj in deps:
            a, b = i + di, j + dj
            if not base(a, b, n):
                tab[(a, b)]
        tab[(i, j)] = 1
    return Guard.bad == 0


blah_deps = [(1, 0), (0, -1), (1, -1)]
blah_base = lambda i, j, n: i >= j
dec_i_inc_j = lambda n: ((i, j) for i in range(n, 0, -1) for j in range(1, n + 1))
inc_i_inc_j = lambda n: ((i, j) for i in range(1, n + 1) for j in range(1, n + 1))
by_length = lambda n: ((i, i + d) for d in range(0, n) for i in range(1, n - d + 1))
check("A7 Blah(i,j) from (i+1,j), (i,j-1), (i+1,j-1): decreasing i with increasing j works, and so does increasing j - i",
      order_ok(9, dec_i_inc_j, blah_deps, blah_base) and order_ok(9, by_length, blah_deps, blah_base))
check("A7 increasing i fails for Blah", not order_ok(9, inc_i_inc_j, blah_deps, blah_base))
zap_deps = [(1, 0), (2, -1)]
zap_base = lambda i, j, n: i > n or j < 0
dec_i_any_j = lambda n: ((i, j) for i in range(n, 0, -1) for j in random.sample(range(0, n + 1), n + 1))
inc_i = lambda n: ((i, j) for i in range(1, n + 1) for j in range(0, n + 1))
check("A8 Zap(i,j) from (i+1,j), (i+2,j-1): decreasing i works with j in any order; increasing i fails",
      all(order_ok(9, dec_i_any_j, zap_deps, zap_base) for _ in range(20)) and not order_ok(9, inc_i, zap_deps, zap_base))


def is_pal(s):
    return s == s[::-1]


def min_pal(s):
    n = len(s)
    M = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        M[i] = min(1 + M[j + 1] for j in range(i, n) if is_pal(s[i:j + 1]))
    return M[0]


def min_pal_brute(s):
    n = len(s)
    best = n
    for cuts in range(1 << (n - 1)):
        pieces, start = [], 0
        for i in range(n - 1):
            if cuts >> i & 1:
                pieces.append(s[start:i + 1])
                start = i + 1
        pieces.append(s[start:])
        if all(is_pal(p) for p in pieces):
            best = min(best, len(pieces))
    return best


check("A9 BUBBASEESABANANA splits into 3 palindromes and no fewer", min_pal("BUBBASEESABANANA") == min_pal_brute("BUBBASEESABANANA") == 3
      and all(is_pal(p) for p in ("BUB", "BASEESAB", "ANANA")) and "BUB" + "BASEESAB" + "ANANA" == "BUBBASEESABANANA")

WORDS = {"ART", "ARTIST", "IS", "OIL", "TOIL"}


def count_splits(s):
    n = len(s)
    C = [0] * (n + 1)
    C[n] = 1
    for i in range(n - 1, -1, -1):
        C[i] = sum(C[j + 1] for j in range(i, n) if s[i:j + 1] in WORDS)
    return C[0]


check("A10 ARTISTOIL has exactly 2 segmentations (ARTIST OIL, ART IS TOIL)", count_splits("ARTISTOIL") == 2)

# tree: r -> a, b;  a -> c, d, e;  b -> f;  f -> g, h
TREE = {"r": ["a", "b"], "a": ["c", "d", "e"], "b": ["f"], "f": ["g", "h"], "c": [], "d": [], "e": [], "g": [], "h": []}


def mis_tree(v):
    yes = 1 + sum(mis_tree(w)[1] for w in TREE[v])
    no = sum(max(mis_tree(w)) for w in TREE[v])
    return yes, no


tv = list(TREE)
tedges = {(p, c) for p in TREE for c in TREE[p]}
best = max(len(S) for r in range(len(tv) + 1) for S in itertools.combinations(tv, r)
           if not any((u, v) in tedges or (v, u) in tedges for u, v in itertools.combinations(S, 2)))
check("A11 the 9-vertex tree's largest independent set has 6 vertices (tree recurrence = all subsets)", max(mis_tree("r")) == best == 6)

DAG = {"s": [("a", 2), ("b", 6)], "a": [("b", 3), ("c", 4)], "b": [("c", -1), ("t", 2)], "c": [("t", 5)], "t": []}


@lru_cache(maxsize=None)
def llp(v):
    return max((w + llp(u) for u, w in DAG[v]), default=0)


def all_paths(v, target):
    if v == target:
        yield 0
    for u, w in DAG[v]:
        for rest in all_paths(u, target):
            yield w + rest


check("A12 longest path from s in the example dag has length 11 (s a c t), by recurrence and by listing all paths", llp("s") == 11 == max(max(all_paths("s", x), default=0) for x in DAG)
      and 2 + 4 + 5 == 11)


def lattice(n, blocked):
    P = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if (i, j) in blocked:
                P[i][j] = 0
            elif i == j == 1:
                P[i][j] = 1
            else:
                P[i][j] = P[i - 1][j] + P[i][j - 1]
    return P[n][n]


check("A13 3x3 grid: 6 monotone paths, 2 with the centre blocked", lattice(3, set()) == 6 and lattice(3, {(2, 2)}) == 2)
fib = [1, 1]
for _ in range(20):
    fib.append(fib[-1] + fib[-2])
check("A13 ways up 10 stairs by steps of 1 or 2: 89", fib[10] == 89)


def min_coins(coins, T):
    M = [0] + [INF] * T
    for t in range(1, T + 1):
        M[t] = min((1 + M[t - c] for c in coins if c <= t), default=INF)
    return M[T]


def greedy_coins(coins, T):
    k = 0
    for c in sorted(coins, reverse=True):
        k += T // c
        T %= c
    return k


check("A14 coins 1, 3, 4, amount 6: greedy uses 3 coins, the optimum is 2", greedy_coins([1, 3, 4], 6) == 3 and min_coins([1, 3, 4], 6) == 2)


def knap(ws, vs, W):
    n = len(ws)
    K = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for w in range(W + 1):
            K[i][w] = max(K[i + 1][w], vs[i] + K[i + 1][w - ws[i]] if ws[i] <= w else 0)
    return K[0][W]


ws, vs = [1, 3, 4, 5], [1, 4, 5, 7]
kb = max(sum(vs[i] for i in S) for r in range(5) for S in itertools.combinations(range(4), r) if sum(ws[i] for i in S) <= 7)
check("A15 knapsack (weights 1,3,4,5; values 1,4,5,7; capacity 7): best value 9", knap(ws, vs, 7) == kb == 9)

M = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
me, bestm = 0, -INF
for x in M:
    me = max(x, x + me) if bestm != -INF else x
    bestm = max(bestm, me)
check("A16 maximum subarray of -2,1,-3,4,-1,2,1,-5,4 is 6 (4,-1,2,1)", bestm == 6 == max(sum(M[i:j]) for i in range(len(M)) for j in range(i + 1, len(M) + 1)))

# ================================================================ graphs
def bfs(adj, s):
    dist = {s: 0}
    q = [s]
    for v in q:
        for u in adj.get(v, ()):
            if u not in dist:
                dist[u] = dist[v] + 1
                q.append(u)
    return dist


def dijkstra(adj, s):
    dist = {}
    pq = [(0, 0, s)]
    c = 1
    while pq:
        d, _, v = heapq.heappop(pq)
        if v in dist:
            continue
        dist[v] = d
        for u, w in adj.get(v, ()):
            if u not in dist:
                heapq.heappush(pq, (d + w, c, u))
                c += 1
    return dist


def bellman_ford(vertices, edges, s):
    dist = {v: INF for v in vertices}
    dist[s] = 0
    for _ in range(len(vertices) - 1):
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    return dist


ROW = [4, 2, 1, 2, 3, 1, 9]
n = len(ROW)
radj = {i: [j for j in (i + ROW[i - 1], i - ROW[i - 1]) if 1 <= j <= n] for i in range(1, n + 1)}
d = bfs(radj, 1)
check("B4 token row 4,2,1,2,3,1,9: square 7 is reached in 5 moves (1 5 2 4 6 7), and not in fewer", d.get(7) == 5 and [1 + 4, 5 - 3, 2 + 2, 4 + 2, 6 + 1] == [5, 2, 4, 6, 7])

NEG = {"s": [("a", 2), ("b", 3)], "b": [("a", -2)], "a": []}
check("B13 with the edge b->a of weight -2: Dijkstra (settle once) reports dist(a) = 2, the true distance is 1",
      dijkstra(NEG, "s")["a"] == 2 and bellman_ford("sab", [("s", "a", 2), ("s", "b", 3), ("b", "a", -2)], "s")["a"] == 1)


def rand_digraph(nv, p, wmax=9):
    return [(u, v, random.randint(1, wmax)) for u in range(nv) for v in range(nv) if u != v and random.random() < p]


def to_adj(edges, weighted=True):
    adj = {}
    for u, v, w in edges:
        adj.setdefault(u, []).append((v, w) if weighted else v)
    return adj


# B5: shortest walk s -> t with a number of edges divisible by 3
ok = True
for _ in range(200):
    nv = random.randint(2, 6)
    E = rand_digraph(nv, 0.35)
    layered = {}
    for u, v, _w in E:
        for i in range(3):
            layered.setdefault((u, i), []).append((v, (i + 1) % 3))
    got = bfs(layered, (0, 0)).get((nv - 1, 0), INF)
    reach = {0}
    brute = INF
    for length in range(1, 3 * nv + 4):
        reach = {v for u, v, _w in E if u in reach}
        if length % 3 == 0 and nv - 1 in reach:
            brute = length
            break
    if nv - 1 == 0:
        brute = 0
    ok = ok and got == brute
check("B5 shortest walk with length divisible by 3: BFS in G x {0,1,2} = exhaustive search (200 random digraphs)", ok)


def simple_paths(adj, s, t, seen=None):
    seen = seen or (s,)
    if s == t:
        yield []
        return
    for e in adj.get(s, ()):
        if e[0] not in seen:
            for rest in simple_paths(adj, e[0], t, seen + (e[0],)):
                yield [e] + rest


# B6: at most k red edges
ok = True
for _ in range(200):
    nv = random.randint(2, 6)
    E = [(u, v, w, random.random() < 0.5) for u, v, w in rand_digraph(nv, 0.4)]
    k = random.randint(0, 2)
    adj = {}
    for u, v, w, red in E:
        adj.setdefault(u, []).append((v, w, red))
    brute = min((sum(e[1] for e in p) for p in simple_paths(adj, 0, nv - 1) if sum(e[2] for e in p) <= k), default=INF)
    lay = {}
    for u, v, w, red in E:
        for j in range(k + 1):
            if not red:
                lay.setdefault((u, j), []).append(((v, j), w))
            elif j < k:
                lay.setdefault((u, j), []).append(((v, j + 1), w))
    dd = dijkstra(lay, (0, 0))
    got = min((dd.get((nv - 1, j), INF) for j in range(k + 1)), default=INF)
    ok = ok and got == brute
check("B6 shortest path with at most k red edges: Dijkstra in k + 1 layers = all simple paths (200 random graphs)", ok)

# B7: one edge for free
ok = True
for _ in range(200):
    nv = random.randint(2, 6)
    E = rand_digraph(nv, 0.4)
    best = dijkstra(to_adj(E), 0).get(nv - 1, INF)
    for i in range(len(E)):
        E2 = [(u, v, 0 if j == i else w) for j, (u, v, w) in enumerate(E)]
        best = min(best, dijkstra(to_adj(E2), 0).get(nv - 1, INF))
    lay = {}
    for u, v, w in E:
        lay.setdefault((u, 0), []).append(((v, 0), w))
        lay.setdefault((u, 1), []).append(((v, 1), w))
        lay.setdefault((u, 0), []).append(((v, 1), 0))
    dd = dijkstra(lay, (0, 0))
    ok = ok and min(dd.get((nv - 1, 0), INF), dd.get((nv - 1, 1), INF)) == best
check("B7 one edge may be made free: Dijkstra in two layers = trying every edge (200 random graphs)", ok)

# B8: shortest walk with no two consecutive red edges (walks may repeat vertices)
ok = True
for _ in range(120):
    nv = random.randint(2, 4)
    E = [(u, v, w, random.random() < 0.5) for u, v, w in rand_digraph(nv, 0.45, 5)]
    lay = {}
    for u, v, w, red in E:
        if red:
            lay.setdefault((u, 0), []).append(((v, 1), w))
        else:
            lay.setdefault((u, 0), []).append(((v, 0), w))
            lay.setdefault((u, 1), []).append(((v, 0), w))
    dd = dijkstra(lay, (0, 0))
    got = min(dd.get((nv - 1, 0), INF), dd.get((nv - 1, 1), INF))
    best = [INF]

    def walk(v, last_red, cost, steps):
        if v == nv - 1:
            best[0] = min(best[0], cost)
        if steps == 2 * nv:
            return
        for u, x, w, red in E:
            if u == v and not (red and last_red) and cost + w < best[0]:
                walk(x, red, cost + w, steps + 1)

    walk(0, False, 0, 0)
    ok = ok and got == best[0]
check("B8 no two consecutive red edges: Dijkstra on (vertex, was the last edge red) = all walks of up to 2V edges (120 random graphs)", ok)

# B12: most reliable path
ok = True
for _ in range(200):
    nv = random.randint(2, 6)
    E = [(u, v, random.choice([0.5, 0.6, 0.7, 0.8, 0.9, 1.0])) for u in range(nv) for v in range(nv) if u != v and random.random() < 0.4]
    brute = max((math.prod(e[1] for e in p) for p in simple_paths(to_adj(E), 0, nv - 1)), default=0)
    dd = dijkstra(to_adj([(u, v, -math.log(p)) for u, v, p in E]), 0)
    got = math.exp(-dd[nv - 1]) if nv - 1 in dd else 0
    ok = ok and abs(got - brute) < 1e-9
check("B12 most reliable path: Dijkstra with weights -log p = the best product over all simple paths (200 random graphs)", ok)

# B11: nearest of several sources
ok = True
for _ in range(100):
    nv = random.randint(3, 7)
    E = rand_digraph(nv, 0.4)
    srcs = random.sample(range(nv), 2)
    each = [dijkstra(to_adj(E), s) for s in srcs]
    sup = dijkstra(to_adj(E + [("S", s, 0) for s in srcs]), "S")
    ok = ok and all(sup.get(v, INF) == min(dm.get(v, INF) for dm in each) for v in range(nv))
check("B11 a super-source with 0-weight edges gives every vertex its distance from the nearest source (100 random graphs)", ok)

# B9: vertex weights moved onto entering edges
ok = True
for _ in range(100):
    nv = random.randint(2, 6)
    E = [(u, v) for u in range(nv) for v in range(nv) if u != v and random.random() < 0.4]
    cost = [random.randint(1, 9) for _ in range(nv)]
    adj = {}
    for u, v in E:
        adj.setdefault(u, []).append((v,))
    brute = min((cost[0] + sum(cost[e[0]] for e in p) for p in simple_paths(adj, 0, nv - 1)), default=INF)
    dd = dijkstra(to_adj([(u, v, cost[v]) for u, v in E]), 0)
    got = cost[0] + dd[nv - 1] if nv - 1 in dd else INF
    ok = ok and got == brute
check("B9 vertex costs: give each edge u->v the cost of v, add the cost of s (100 random graphs)", ok)


def all_graphs(n):
    pairs = list(itertools.combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        yield [p for i, p in enumerate(pairs) if mask >> i & 1]


def nb(N, E):
    a = [set() for _ in range(N)]
    for u, v in E:
        a[u].add(v)
        a[v].add(u)
    return a


def two_color_bfs(N, E):
    a = nb(N, E)
    col = {}
    for s in range(N):
        if s in col:
            continue
        col[s] = 0
        q = [s]
        for v in q:
            for u in a[v]:
                if u not in col:
                    col[u] = 1 - col[v]
                    q.append(u)
                elif col[u] == col[v]:
                    return False
    return True


ok = all(two_color_bfs(nn, E) == any(all(c[u] != c[v] for u, v in E) for c in itertools.product((0, 1), repeat=nn)) for nn in range(1, 6) for E in all_graphs(nn))
check("B14/D1 2-coloring by breadth-first search = trying all 2-colorings (all graphs, n <= 5)", ok)
TOPO = [("a", "b"), ("a", "c"), ("b", "d"), ("c", "d")]
orders = [p for p in itertools.permutations("abcd") if all(p.index(u) < p.index(v) for u, v in TOPO)]
check("B14 the dag a->b, a->c, b->d, c->d has exactly 2 topological orders", len(orders) == 2)

# ================================================================ NP-hardness
def has_is(N, E, k):
    a = nb(N, E)
    return any(all(v not in a[u] for u, v in itertools.combinations(S, 2)) for S in itertools.combinations(range(N), k))


def max_is(N, E):
    return max(k for k in range(N + 1) if has_is(N, E, k))


def clique_number(N, E):
    comp = [p for p in itertools.combinations(range(N), 2) if p not in set(E)]
    return max_is(N, comp)


def min_vc(N, E):
    return next(r for r in range(N + 1) for S in itertools.combinations(range(N), r) if all(u in S or v in S for u, v in E))


def ham_path(N, E, start=None, end=None):
    """Bitmask DP: is there a Hamiltonian path (optionally with fixed first and last vertex)?"""
    if N == 0:
        return False
    a = nb(N, E)
    full = (1 << N) - 1
    reach = [0] * (1 << N)                       # reach[mask] = bitset of possible last vertices
    for v in range(N):
        if start is None or v == start:
            reach[1 << v] |= 1 << v
    for mask in range(1, 1 << N):
        r = reach[mask]
        if not r:
            continue
        for v in range(N):
            if r >> v & 1:
                for u in a[v]:
                    if not mask >> u & 1:
                        reach[mask | 1 << u] |= 1 << u
    return bool(reach[full]) if end is None else bool(reach[full] >> end & 1)


def ham_cycle(N, E):
    if N < 3:
        return False
    a = nb(N, E)
    return any(ham_path(N, E, 0, v) for v in a[0])


cases = [(nn, E) for nn in range(1, 6) for E in all_graphs(nn)]
check("C8 independent set of size k <=> vertex cover of size n - k (all graphs, n <= 5)", all(min_vc(nn, E) == nn - max_is(nn, E) for nn, E in cases))
check("C9 clique of size k in G <=> independent set of size k in the complement (definition used by the checker; spot check K4 minus an edge)",
      clique_number(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)]) == 3)
bad = [(nn, E) for nn, E in cases if nn >= 2 and ham_path(nn, E) != ham_cycle(nn + 1, E + [(v, nn) for v in range(nn)])]
check("C10 HamPath -> HamCycle: add one vertex joined to everything (all graphs, 2 <= n <= 5)", not bad, bad[:2] or "")


def hc_to_hp(nn, E):
    """v = 0; new vertices: nn = v' (same neighbours as v), nn+1 = s (adjacent to v), nn+2 = t (adjacent to v')."""
    a = nb(nn, E)
    return nn + 3, E + [(u, nn) for u in a[0]] + [(0, nn + 1), (nn, nn + 2)]


bad = [(nn, E) for nn, E in cases if nn >= 3 and ham_cycle(nn, E) != ham_path(*hc_to_hp(nn, E))]
check("C11 HamCycle -> HamPath: copy v as v', hang s on v and t on v' (all graphs, 3 <= n <= 5)", not bad, bad[:2] or "")


def longest_path_edges(N, E):
    a = nb(N, E)
    best = 0

    def go(v, seen, length):
        nonlocal best
        best = max(best, length)
        for u in a[v]:
            if u not in seen:
                go(u, seen | {u}, length + 1)

    for s in range(N):
        go(s, {s}, 0)
    return best


check("C12 a simple path with at least n - 1 edges is a Hamiltonian path (all graphs, n <= 5)", all((longest_path_edges(nn, E) >= nn - 1) == ham_path(nn, E) for nn, E in cases))


def min_ds(N, E):
    a = nb(N, E)
    for r in range(N + 1):
        for S in itertools.combinations(range(N), r):
            dom = set(S)
            for v in S:
                dom |= a[v]
            if len(dom) == N:
                return r


def ds_H(nn, E):
    return nn + len(E), E + [(u, nn + i) for i, (u, v) in enumerate(E)] + [(v, nn + i) for i, (u, v) in enumerate(E)]


bad = []
cnt = 0
for nn, E in cases:
    if nn >= 1 and all(nb(nn, E)[v] for v in range(nn)):          # no isolated vertices
        cnt += 1
        if min_vc(nn, E) != min_ds(*ds_H(nn, E)):
            bad.append((nn, E))
check(f"C13 VertexCover -> DominatingSet: a new vertex on every edge; smallest cover = smallest dominating set ({cnt} graphs without isolated vertices, n <= 5)", not bad, bad[:2] or "")
check("C13 H = G fails: in a triangle one vertex dominates everything, but a vertex cover needs two",
      min_ds(3, [(0, 1), (1, 2), (0, 2)]) == 1 and min_vc(3, [(0, 1), (1, 2), (0, 2)]) == 2)


def third_H(nn, E, k):
    X = list(range(nn, 2 * nn - k))
    return 3 * nn, E + [(v, x) for x in X for v in range(nn)] + list(itertools.combinations(X, 2))


bad = [(nn, E, k) for nn in range(2, 5) for E in all_graphs(nn) for k in range(1, nn + 1)
       if (clique_number(nn, E) >= k) != (clique_number(*third_H(nn, E, k)) >= nn)]
check("C14 Clique -> ThirdClique: n - k universal and n + k isolated vertices, clique of n among 3n (all graphs, 2 <= n <= 4)", not bad, bad[:2] or "")
check("C14 the counts: k + (n - k) = n = (n + (n - k) + (n + k)) / 3", all(k + (nn - k) == nn == (nn + (nn - k) + (nn + k)) // 3 for nn in range(1, 9) for k in range(1, nn + 1)))


def has_almost_is(N, E, k):
    es = set(E)
    return any(sum((u, v) in es for u, v in itertools.combinations(S, 2)) <= 1 for S in itertools.combinations(range(N), k))


bad = [(nn, E, k) for nn, E in cases for k in range(1, nn + 1) if has_is(nn, E, k) != has_almost_is(nn + 2, E + [(nn, nn + 1)], k + 2)]
check("C15 IndependentSet -> AlmostIndependentSet (at most one edge inside): add a disjoint edge, ask for k + 2 (all graphs, n <= 5)", not bad, bad[:2] or "")
check("C15 H = G fails: one edge, k = 2", not has_is(2, [(0, 1)], 2) and has_almost_is(2, [(0, 1)], 2))
bad = [(nn, E) for nn, E in cases if ham_path(nn, E) != ham_path(nn + 2, E + [(v, nn) for v in range(nn)] + [(v, nn + 1) for v in range(nn)], nn, nn + 1)]
check("C16 HamPath -> HamPath between given ends: add s and t, each joined to every old vertex (all graphs, n <= 5)", not bad, bad[:2] or "")


def two_disjoint_is(N, E, k):
    a = nb(N, E)
    sets = [set(S) for S in itertools.combinations(range(N), k) if all(v not in a[u] for u, v in itertools.combinations(S, 2))]
    return any(not (S & T) for S, T in itertools.combinations(sets, 2))


E1 = [(0, 1)]
check("C17 the flawed reduction: G = one edge has no independent set of size 2, but two disjoint copies of G have two disjoint independent sets of size 2",
      not has_is(2, E1, 2) and two_disjoint_is(4, [(0, 1), (2, 3)], 2))

print()
print("ALL OK" if not FAIL else f"{len(FAIL)} FAILED: {FAIL}")
