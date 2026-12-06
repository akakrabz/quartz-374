#!/usr/bin/env python3
"""Checks for the final-exam practice pages (CS/ECE 374 A, Fall 2026):

  content/3-homework-and-exams/final-practice-1.md
  content/3-homework-and-exams/final-practice-2.md
  content/3-homework-and-exams/final-practice-3.md
  content/0-toolkit/10-final-review.md (the examples it quotes from the three tests)

No official solutions had been posted when the pages were written (Dec 5, 2026).  Every algorithm and recurrence on the
pages is implemented exactly as the page states it and compared with brute force that does not use the page's idea
(exhaustive search over all paths, walks, subsets, subsequences, tilings, move sequences or splits), on all small inputs
or many random ones.  Every NP-hardness reduction is run on small graphs and compared, instance by instance, with brute
force for both problems.  Every automaton and regular expression is compared with the definition of its language on all
short strings, and every fooling set with an explicit distinguishing suffix.  Every evaluation order is run with a guard
that fails on a read before a write.  Every recurrence solution is checked numerically.  The true/false items about
reductions are checked on an explicit model of the machine's behavior (accept, reject, hang)."""
import functools
import heapq
import itertools
import math
import os
import random
import sys
from collections import deque

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from automata import DFA, Regex, first_difference, strings  # noqa: E402

random.seed(1211)
sys.setrecursionlimit(100000)
INF = math.inf
FAIL = []


def check(name, cond, detail=""):
    print(("OK   " if cond else "FAIL ") + name + (f"  [{detail}]" if detail != "" else ""))
    if not cond:
        FAIL.append(name)


class Guarded:
    """A table that fails if an entry is read before it is written (checks an evaluation order)."""

    def __init__(self):
        self.d = {}
        self.bad = 0

    def __getitem__(self, key):
        if key not in self.d:
            self.bad += 1
            return 0
        return self.d[key]

    def __setitem__(self, key, value):
        self.d[key] = value


def ratios(T, bound, ns):
    return [T(n) / bound(n) for n in ns]


def settles(values, tol=0.02):
    """The last few ratios agree to within tol (relative): the claimed bound is tight."""
    tail = values[-4:]
    return max(tail) / min(tail) < 1 + tol


# ----------------------------------------------------------------------------------------------------- graph helpers
def all_graphs(n):
    pairs = list(itertools.combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        yield n, {p for i, p in enumerate(pairs) if mask >> i & 1}


def random_graph(n, p):
    return n, {(u, v) for u, v in itertools.combinations(range(n), 2) if random.random() < p}


def adj_of(n, E):
    A = {v: set() for v in range(n)}
    for u, v in E:
        A[u].add(v)
        A[v].add(u)
    return A


def has_ham_path(n, E, verts=None):
    verts = list(range(n)) if verts is None else list(verts)
    A = adj_of(n, E)
    if len(verts) <= 1:
        return True
    return any(all(p[i + 1] in A[p[i]] for i in range(len(p) - 1)) for p in itertools.permutations(verts))


def has_ham_cycle(n, E, verts=None):
    """Simple cycle through every vertex of verts (at least 3 of them)."""
    verts = list(range(n)) if verts is None else list(verts)
    if len(verts) < 3:
        return False
    A = adj_of(n, E)
    first, rest = verts[0], verts[1:]
    for p in itertools.permutations(rest):
        cyc = (first,) + p
        if all(cyc[(i + 1) % len(cyc)] in A[cyc[i]] for i in range(len(cyc))):
            return True
    return False


def connected(n, E):
    if n == 0:
        return True
    A = adj_of(n, E)
    seen, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for v in A[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == n


def is_tree(n, E):
    return connected(n, E) and len(E) == n - 1


def independent(S, E):
    return not any(u in S and v in S for u, v in E)


def alpha(n, E):
    return max(len(S) for r in range(n + 1) for S in map(set, itertools.combinations(range(n), r)) if independent(S, E))


def dijkstra(adj, src):
    dist = {src: 0}
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, INF):
            continue
        for v, w in adj.get(u, []):
            if d + w < dist.get(v, INF):
                dist[v] = d + w
                heapq.heappush(pq, (d + w, v))
    return dist


# =====================================================================================================================
print("=" * 30, "Practice final 1", "=" * 30)

# ---------------------------------------------------------------------------------------------- Problem 1 (true/false)
check("F1 1(a)1: (∅*)* = {ε} is finite", all((w == "") == Regex("(∅*)*", alphabet="01").matches(w) for w in strings("01", 8)))
check("F1 1(a)4: 0* is infinite, regular (so in P, so not NP-hard unless P = NP)",
      all(Regex("0*", alphabet="01").matches("0" * k) for k in range(20)))

# 1(b): trees with a Hamiltonian path are exactly the paths; HamPath reduces to Tree ∪ HamPath
ok_paths, ok_union = True, True
two_triangles = (6, {(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)})
check("F1 1(b): the fixed NO instance (two disjoint triangles) is neither a tree nor Hamiltonian-path",
      not is_tree(*two_triangles) and not has_ham_path(*two_triangles))
for n in range(1, 6):
    for g in all_graphs(n):
        nn, E = g
        tree, hp = is_tree(nn, E), has_ham_path(nn, E)
        if tree:
            deg = adj_of(nn, E)
            is_path = all(len(deg[v]) <= 2 for v in range(nn))
            ok_paths &= (hp == is_path)
        # the reduction on the page: a tree that is not a path ↦ two triangles; everything else ↦ itself
        if tree and not all(len(adj_of(nn, E)[v]) <= 2 for v in range(nn)):
            out = two_triangles
        else:
            out = g
        in_union = is_tree(*out) or has_ham_path(*out)
        ok_union &= (in_union == hp)
check("F1 1(b)2: a tree has a Hamiltonian path iff it is a path (all graphs, n ≤ 5), so Tree ∩ HamPath ∈ P", ok_paths)
check("F1 1(b)3: G ∈ HamPath ⟺ f(G) ∈ Tree ∪ HamPath for the page's reduction f (all graphs, n ≤ 5)", ok_union)

# ---------------------------------------------------------------------------------------------- Problem 2
@functools.lru_cache(None)
def T_a(n):
    return 1 if n < 3 else 3 * T_a(n // 3) + n * n


@functools.lru_cache(None)
def T_b(n):
    return 1 if n < 6 else T_b(n // 2) + T_b(n // 3) + T_b(n // 6) + n


ns3 = [3 ** k for k in range(8, 20)]
check("F1 2(a)1: 3T(n/3) + n² is Θ(n²) (ratio to n² settles), hence also O(n² log n)", settles(ratios(T_a, lambda n: n * n, ns3)))
ns6 = [6 ** k for k in range(4, 14)]
rb = ratios(T_b, lambda n: n, ns6)
rbl = ratios(T_b, lambda n: n * math.log(n), ns6)
check("F1 2(a)2: T(n/2) + T(n/3) + T(n/6) + n is Θ(n log n), not O(n): T/n grows by a constant per factor 6, T/(n log n) settles",
      all(1.7 < b - a < 1.8 for a, b in zip(rb[-5:], rb[-4:])) and settles(rbl, 0.02), f"T/n: {rb[-5]:.2f} → {rb[-1]:.2f}")
forest_E = {(i, i + 1) for i in range(225)}  # a path on vertices 0..225, plus vertices 226..373 isolated
parent = list(range(374))


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


acyclic = True
for u, v in forest_E:
    ru, rv = find(u), find(v)
    acyclic &= ru != rv
    parent[ru] = rv
check("F1 2(a)3: a path on 226 vertices plus 148 isolated vertices is a forest with 374 vertices and 225 edges",
      acyclic and len(forest_E) == 225 and 226 + 148 == 374)


def ohio_cycle(A):
    """Does the dependency graph of Ohio contain a cycle?  A is 1-indexed (A[0] unused)."""
    n = len(A) - 1
    color = {}

    def dfs(i):
        if i < 1 or i > n:
            return False
        if color.get(i) == 1:
            return True
        if color.get(i) == 2:
            return False
        color[i] = 1
        if dfs(i + A[i]) or dfs(i - A[i]):
            return True
        color[i] = 2
        return False

    return any(dfs(i) for i in range(1, n + 1))


check("F1 2(a)5: A = [1, 1]: Ohio(1) calls Ohio(2), which calls Ohio(1) — the recursion is cyclic", ohio_cycle([None, 1, 1]))
check("F1 2(a)5: A[i] = 0 makes Ohio(i) call itself", ohio_cycle([None, 0]))
G = Guarded()
A = [None, 2, 1, 3]
for i in range(1, 4):
    G[i] = A[i] + max(G[i + A[i]] if i + A[i] <= 3 else 0, G[i - A[i]] if i - A[i] >= 1 else 0)
check("F1 2(a)5: filling by increasing i reads Ohio(i + A[i]) before it is written (A = [2, 1, 3])", G.bad > 0)


# 2(b): model the machine M on w as 'accept', 'reject' or 'hang'
def aurora(m, x):
    if x in ("STEAMED", "HAMS", "UTICA"):
        return "hang" if m == "hang" else "reject"
    return "accept"


def in_chalmers(machine):
    return machine("STEAMED") == "accept" and machine("HAMS") == "accept"


def decide_halt_chalmers(m):
    return in_chalmers(lambda x: aurora(m, x))


rows = {m: decide_halt_chalmers(m) for m in ("accept", "reject", "hang")}
check("F1 2(b)1: if M hangs on w, AuroraBorealis accepts ALBANY", aurora("hang", "ALBANY") == "accept")
check("F1 2(b)2: if M accepts w, SuperNintendo REJECTS ⟨AuroraBorealis⟩ (AuroraBorealis rejects STEAMED)", rows["accept"] is False)
check("F1 2(b)3: if M hangs on w, DecideHalt rejects", rows["hang"] is False)
check("F1 2(b)4: DecideHalt rejects every input, so it does not decide Halt", not any(rows.values()))

# ---------------------------------------------------------------------------------------------- Problem 3 (AVL count)
def random_full_tree(leaves):
    """A random full binary tree with the given number of leaves: None is a leaf, (L, R) an internal node."""
    if leaves == 1:
        return None
    k = random.randint(1, leaves - 1)
    return (random_full_tree(k), random_full_tree(leaves - k))


def avl_count(v):  # the page's algorithm: returns (height, number of AVL-balanced vertices)
    if v is None:
        return 0, 1
    hl, cl = avl_count(v[0])
    hr, cr = avl_count(v[1])
    return 1 + max(hl, hr), cl + cr + (1 if abs(hl - hr) <= 1 else 0)


def height_brute(v):  # longest root-to-leaf path, by listing every path
    if v is None:
        return 0
    paths = []

    def walk(u, d):
        if u is None:
            paths.append(d)
        else:
            walk(u[0], d + 1)
            walk(u[1], d + 1)

    walk(v, 0)
    return max(paths)


def avl_brute(v):
    nodes = []

    def collect(u):
        nodes.append(u)
        if u is not None:
            collect(u[0])
            collect(u[1])

    collect(v)
    return sum(1 for u in nodes if u is None or abs(height_brute(u[0]) - height_brute(u[1])) <= 1)


ok = all(avl_count(t)[1] == avl_brute(t) for t in (random_full_tree(random.randint(1, 30)) for _ in range(400)))
check("F1 3: AVLCount equals a brute-force count on 400 random full binary trees (up to 30 leaves)", ok)

# ---------------------------------------------------------------------------------------------- Problem 4
def two_copies(n, E):
    return 2 * n, E | {(u + n, v + n) for u, v in E}


def has_bicycle(n, E):
    """Two vertex-disjoint simple cycles of equal length covering all vertices (brute force over all splits)."""
    if n % 2:
        return False
    for S in itertools.combinations(range(1, n), n // 2 - 1):
        S = (0,) + S
        rest = [v for v in range(n) if v not in S]
        if has_ham_cycle(n, E, S) and has_ham_cycle(n, E, rest):
            return True
    return False


ok, yes = True, 0
for n in range(1, 5):
    for g in all_graphs(n):
        hc = has_ham_cycle(*g)
        yes += hc
        ok &= (hc == has_bicycle(*two_copies(*g)))
for _ in range(60):
    g = random_graph(5, 0.6)
    hc = has_ham_cycle(*g)
    yes += hc
    ok &= (hc == has_bicycle(*two_copies(*g)))
check("F1 4(a): G has a Hamiltonian cycle ⟺ two disjoint copies of G have a Hamiltonian bicycle (all graphs n ≤ 4, 60 random n = 5)",
      ok, f"{yes} yes-instances")


def three_colorable(n, E):
    return any(all(c[u] != c[v] for u, v in E) for c in itertools.product(range(3), repeat=n))


def complement(n, E):
    return n, {p for p in itertools.combinations(range(n), 2) if p not in E}


def clique_partition_3(n, E):
    """A partition of V into exactly 3 non-empty cliques (brute force over all labelings)."""
    A = adj_of(n, E)
    for lab in itertools.product(range(3), repeat=n):
        if len(set(lab)) < 3:
            continue
        if all(lab[u] != lab[v] or v in A[u] for u, v in itertools.combinations(range(n), 2)):
            return True
    return False


def reduce_3color(n, E):  # the page's reduction
    if n < 3:
        return 3, set()  # three isolated vertices: three one-vertex cliques
    return complement(n, E)


ok, yes = True, 0
for n in range(1, 6):
    for g in all_graphs(n):
        c = three_colorable(*g)
        yes += c
        ok &= (c == clique_partition_3(*reduce_3color(*g)))
for _ in range(40):
    g = random_graph(6, 0.5)
    c = three_colorable(*g)
    yes += c
    ok &= (c == clique_partition_3(*reduce_3color(*g)))
check("F1 4(b): G is 3-colorable ⟺ the reduction's output has a clique partition of size 3 (all graphs n ≤ 5, 40 random n = 6)",
      ok, f"{yes} yes-instances")

# ---------------------------------------------------------------------------------------------- Problem 5
COLORS = ("orange", "green", "purple")


def random_digraph(n, p, wmax=4):
    return [(u, v, random.randint(1, wmax)) for u in range(n) for v in range(n) if u != v and random.random() < p]


def ucs_walks(n, E, s, t, valid_ext, limit=20000):
    """Brute force: best-first search over walk PREFIXES, with no merging of prefixes that end in the same state, so
    it does not use the page's state graph.  valid_ext(last_edge, edge) says whether the edge may follow the walk's
    last edge (None at the start).  Returns the weight of the lightest valid walk from s to t, INF if there is none,
    or None if the search gave up after `limit` prefixes."""
    out = {u: [] for u in range(n)}
    for e in E:
        out[e[0]].append(e)
    pq = [(0, 0, s, None)]
    cnt = 1
    while pq:
        d, _, v, last = heapq.heappop(pq)
        if v == t:
            return d
        for e in out[v]:
            if valid_ext(last, e):
                cnt += 1
                if cnt > limit:
                    return None
                heapq.heappush(pq, (d + e[2], cnt, e[1], e))
    return INF


def page_5a(n, E, color, s, t):
    adj = {}
    for u, v, w in E:
        if color[u] != color[v]:
            adj.setdefault(u, []).append((v, w))
    return dijkstra(adj, s).get(t, INF)


def page_5b(n, E, ecolor, s, t):
    adj = {}
    for (u, v, w) in E:
        c2 = ecolor[(u, v)]
        sources = [(u, None)] if u == s else []
        sources += [(u, c) for c in COLORS if c != c2]
        for src in sources:
            adj.setdefault(src, []).append(((v, c2), w))
    dist = dijkstra(adj, (s, None))
    return min([dist.get((t, c), INF) for c in COLORS] + ([0] if s == t else []))


ok5a = ok5b = True
cmp_a = cmp_b = 0
for _ in range(300):
    n = random.randint(2, 5)
    E = random_digraph(n, 0.5)
    color = {v: random.choice(COLORS) for v in range(n)}
    ecolor = {(u, v): random.choice(COLORS) for u, v, w in E}
    s, t = random.randrange(n), random.randrange(n)
    ba = ucs_walks(n, E, s, t, lambda last, e: color[e[0]] != color[e[1]])
    bb = ucs_walks(n, E, s, t, lambda last, e: last is None or ecolor[(last[0], last[1])] != ecolor[(e[0], e[1])])
    if ba is not None:
        cmp_a += 1
        ok5a &= (ba == page_5a(n, E, color, s, t))
    if bb is not None:
        cmp_b += 1
        ok5b &= (bb == page_5b(n, E, ecolor, s, t))
check("F1 5(a): Dijkstra without same-colored edges = brute force over walks (random graphs, n ≤ 5)", ok5a and cmp_a > 200, f"{cmp_a} compared")
check("F1 5(b): Dijkstra on (vertex, color of the last edge) = brute force over walks (random graphs, n ≤ 5)", ok5b and cmp_b > 200, f"{cmp_b} compared")

# ---------------------------------------------------------------------------------------------- Problem 6 (Vankin)
EX6 = [[-1, 7, -2, 10, -5],
       [8, -4, 3, -6, 0],
       [5, 1, 5, 6, -5],
       [-7, -4, 1, -4, 8],
       [7, 1, -9, 4, 0]]


def vankin_dp(A):
    n = len(A)
    V = [[0] * (n + 1) for _ in range(n + 1)]  # row n and column n are "off the board": 0
    for i in range(n - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            V[i][j] = A[i][j] + max(V[i + 1][j], V[i][j + 1])
    return max(V[i][j] for i in range(n) for j in range(n))


def all_games(A):
    """Every game: a start square and a right/down path that ends by moving off the board.  Yields value lists."""
    n = len(A)

    def walk(i, j, vals):
        vals = vals + [A[i][j]]
        if i == n - 1:
            yield vals  # move down, off the board
        if j == n - 1:
            yield vals  # move right, off the board
        if i < n - 1:
            yield from walk(i + 1, j, vals)
        if j < n - 1:
            yield from walk(i, j + 1, vals)

    for i in range(n):
        for j in range(n):
            yield from walk(i, j, [])


def niknav_dp(A):
    n = len(A)
    NEG = -INF

    @functools.lru_cache(None)
    def pal(i, j, k, l):
        if k < i or l < j or A[i][j] != A[k][l]:
            return NEG
        if (i, j) == (k, l):
            return A[i][j]
        if (k - i) + (l - j) == 1:
            return A[i][j] + A[k][l]
        best = NEG
        for i2, j2 in ((i + 1, j), (i, j + 1)):
            for k2, l2 in ((k - 1, l), (k, l - 1)):
                if 0 <= i2 < n and 0 <= j2 < n and 0 <= k2 < n and 0 <= l2 < n:
                    best = max(best, pal(i2, j2, k2, l2))
        return A[i][j] + A[k][l] + best

    ends = [(k, l) for k in range(n) for l in range(n) if k == n - 1 or l == n - 1]
    return max(pal(i, j, k, l) for i in range(n) for j in range(n) for k, l in ends)


def vankin_brute(A):
    return max(sum(v) for v in all_games(A))


def niknav_brute(A):
    return max(sum(v) for v in all_games(A) if v == v[::-1])


ok_v = ok_n = True
for _ in range(300):
    n = random.randint(1, 4)
    A = [[random.randint(-2, 2) for _ in range(n)] for _ in range(n)]
    ok_v &= vankin_dp(A) == vankin_brute(A)
    ok_n &= niknav_dp(A) == niknav_brute(A)
check("F1 6(a): Vankin's Mile DP = brute force over all games (300 random grids, n ≤ 4)", ok_v)
check("F1 6(b): Vankin's Niknav DP = brute force over all palindromic games (300 random grids, n ≤ 4)", ok_n)
left = [7, -2, 3, 5, 6, -4, 8, 0]
right = [8, -4, 1, 5, 1, -4, 8]
games = list(all_games(EX6))
check("F1 6: the handout's two paths are games of the example grid, worth 23 and 15; only the right one is a palindrome",
      left in games and right in games and sum(left) == 23 and sum(right) == 15 and right == right[::-1] and left != left[::-1])
best29 = [8, 5, 1, 5, 6, -4, 8]
check("F1 6: on the example grid the best Mile score is 29 (8, 5, 1, 5, 6, −4, 8 from row 2, column 1) and the best Niknav score is 15",
      vankin_dp(EX6) == 29 and niknav_dp(EX6) == 15 and best29 in games and sum(best29) == 29, f"{vankin_dp(EX6)}, {niknav_dp(EX6)}")

# ---------------------------------------------------------------------------------------------- Problem 7
AB3 = "012"
D7a = DFA(AB3, ["mod0", "mod1", "mod2"], "mod0", ["mod0"],
          {(f"mod{r}", a): f"mod{(r + int(a)) % 3}" for r in range(3) for a in AB3})
La = lambda w: (w.count("1") + 2 * w.count("2")) % 3 == 0  # noqa: E731
check("F1 7(a): the three-state DFA accepts exactly L_a (all strings over {0,1,2} up to length 8)",
      first_difference(D7a.accepts, La, AB3, 8) is None)
check("F1 7(a): the handout's examples", all(D7a.accepts(w) for w in ("0012", "20210202", "")) and not any(D7a.accepts(w) for w in ("121", "0122210")))
Lb = lambda w: len({w.count("0"), w.count("1"), w.count("2")}) == 3  # noqa: E731
check("F1 7(b): the handout's examples", Lb("110212") and Lb("20220") and not Lb("01212") and not Lb("2120210") and not Lb(""))
ok = all(Lb("0" * i + "1" * j + "2" * (i + j + 1)) and not Lb("0" * j + "1" * j + "2" * (i + j + 1))
         for i in range(12) for j in range(12) if i != j)
check("F1 7(b): fooling set 0*: suffix 1^j 2^(i+j+1) puts 0^i in L_b and 0^j out of it (all i ≠ j < 12)", ok)

# =====================================================================================================================
print("=" * 30, "Practice final 2", "=" * 30)


def runs(w):
    return [len(list(g)) for _, g in itertools.groupby(w)]


La2 = lambda w: w != "" and runs(w)[0] == len(runs(w))  # noqa: E731
check("F2 1(a): the handout's examples", all(La2(w) for w in ("0", "1100000", "0001110")) and not any(La2(w) for w in ("000111", "100011", "")))


def alt(k):  # alternating string of length k starting with 1: k runs of length 1
    return "".join("1" if t % 2 == 0 else "0" for t in range(k))


ok = all(La2("0" * i + alt(i - 1)) and not La2("0" * j + alt(i - 1)) for i in range(1, 14) for j in range(1, 14) if i != j)
check("F2 1(a): fooling set 0^+: suffix z = 1010… of length i−1 puts 0^i in L_a and 0^j out (all i ≠ j ≤ 13)", ok)
Lb2 = lambda w: sum(1 for r in runs(w) if r % 2) % 2 == 0  # noqa: E731
check("F2 1(b): an even number of odd-length runs ⟺ even length (all strings up to length 14)",
      all(Lb2(w) == (len(w) % 2 == 0) for w in strings("01", 14)))
D1b = DFA("01", ["even", "odd"], "even", ["even"], {("even", "0"): "odd", ("even", "1"): "odd", ("odd", "0"): "even", ("odd", "1"): "even"})
check("F2 1(b): the two-state DFA and ((0+1)(0+1))* both describe L_b (strings up to length 12, and exact equivalence)",
      first_difference(D1b.accepts, Lb2, "01", 12) is None and first_difference(Regex("((0+1)(0+1))*", alphabet="01").matches, Lb2, "01", 12) is None
      and D1b.equivalent(Regex("((0+1)(0+1))*", alphabet="01").dfa()))
check("F2 1(b): the handout's examples", all(Lb2(w) for w in ("010111", "1111", "")) and not any(Lb2(w) for w in ("0011100", "11110")))


def aladdin_page(A, B):
    n = len(A)
    start, goal = (0, 0), (n - 1, n - 1)
    seen, q = {start}, deque([start])
    while q:
        i, j = q.popleft()
        for d in (1, -1):
            i2, j2 = i + d * A[i], j + d * B[j]
            if 0 <= i2 < n and 0 <= j2 < n and (i2, j2) not in seen:
                seen.add((i2, j2))
                q.append((i2, j2))
    return goal in seen


def play(A, B, moves):
    i = j = 0
    n = len(A)
    for m in moves:
        d = 1 if m == "R" else -1
        i, j = i + d * A[i], j + d * B[j]
        if not (0 <= i < n and 0 <= j < n):
            return None
    return (i, j)


def aladdin_brute(A, B, maxlen):
    n = len(A)
    for L in range(maxlen + 1):
        for moves in itertools.product("RL", repeat=L):
            if play(A, B, moves) == (n - 1, n - 1):
                return True
    return False


A1 = [7, 5, 4, 1, 2, 3, 3, 2, 3, 1, 4, 2]
B1 = [5, 1, 2, 4, 7, 3, 5, 2, 4, 6, 3, 1]
check("F2 2: right, left, left, right, right, left, right wins the first example", play(A1, B1, "RLLRRLR") == (11, 11))
check("F2 2: the search says the first example is winnable and the second is not",
      aladdin_page(A1, B1) and not aladdin_page([2, 3, 5, 1, 3], [3, 4, 1, 2, 1]))
check("F2 2: second example: after the forced first move right, both second moves leave Aladdin's row",
      play([2, 3, 5, 1, 3], [3, 4, 1, 2, 1], "L") is None and play([2, 3, 5, 1, 3], [3, 4, 1, 2, 1], "RR") is None
      and play([2, 3, 5, 1, 3], [3, 4, 1, 2, 1], "RL") is None)
ok = True
for _ in range(250):
    n = random.randint(1, 3) if _ < 200 else 4
    A = [random.randint(1, n) for _ in range(n)]
    B = [random.randint(1, n) for _ in range(n)]
    ok &= aladdin_page(A, B) == aladdin_brute(A, B, n * n)
check("F2 2: breadth-first search over pairs (i, j) = brute force over all move sequences (250 random puzzles, n ≤ 4)", ok)


def mostly_independent(S, E):
    S = set(S)
    if not S:
        return False
    A = {}
    for u, v in E:
        A.setdefault(u, set()).add(v)
        A.setdefault(v, set()).add(u)
    free = sum(1 for v in S if not (A.get(v, set()) & S))
    return 2 * free > len(S)


def has_mostly_independent(n, E, size):
    return any(mostly_independent(S, E) for r in range(size, n + 1) for S in itertools.combinations(range(n), r))


def reduce_mostly(n, E, k):  # the page's reduction: add a clique on k−1 new vertices, ask for size 2k−1
    C = list(range(n, n + k - 1))
    return n + k - 1, E | set(itertools.combinations(C, 2)), 2 * k - 1


ok, yes = True, 0
cases = [g for n in range(1, 5) for g in all_graphs(n)] + [random_graph(random.choice((5, 6)), 0.45) for _ in range(120)]
for g in cases:
    a = alpha(*g)
    for k in range(1, 5):
        yes += a >= k
        ok &= ((a >= k) == has_mostly_independent(*reduce_mostly(g[0], g[1], k)))
check("F2 3(a): α(G) ≥ k ⟺ G + K_(k−1) has a mostly independent set of size ≥ 2k−1 (all graphs n ≤ 4, 120 random n ∈ {5,6}; k ≤ 4)",
      ok, f"{yes} yes-instances")


def two_disjoint_is(n, E, k):
    sets = [set(S) for S in itertools.combinations(range(n), k) if independent(set(S), E)]
    return any(not (S & T) for S, T in itertools.combinations(sets, 2)) or (k == 0)


def reduce_two(n, E, k):  # join G with an independent set X of k new vertices
    X = range(n, n + k)
    return n + k, E | {(v, x) for v in range(n) for x in X}, k


ok, yes = True, 0
for g in [g for n in range(1, 5) for g in all_graphs(n)] + [random_graph(random.choice((5, 6)), 0.45) for _ in range(100)]:
    a = alpha(*g)
    for k in range(1, 5):
        if k > g[0]:
            continue
        yes += a >= k
        ok &= ((a >= k) == two_disjoint_is(*reduce_two(g[0], g[1], k)))
check("F2 3(b): α(G) ≥ k ⟺ G joined to k new independent vertices has two disjoint independent sets of size k (n ≤ 6, k ≤ min(4, n))",
      ok, f"{yes} yes-instances")


def lps_table(S):
    n = len(S)
    L = [[0] * (n + 1) for _ in range(n + 2)]  # L[i][j] for 1 ≤ i, j ≤ n; 0 when i > j
    for i in range(n, 0, -1):
        for j in range(i, n + 1):
            if i == j:
                L[i][j] = 1
            else:
                best = max(L[i + 1][j], L[i][j - 1])
                if S[i - 1] == S[j - 1]:
                    best = max(best, 2 + L[i + 1][j - 1])
                L[i][j] = best
    return L


def lps(S):
    return lps_table(S)[1][len(S)] if S else 0


def double_pal(S):
    n = len(S)
    if n < 2:
        return 0
    L = lps_table(S)
    return max(L[1][k] + L[k + 1][n] for k in range(1, n))


def subseqs(S):
    for mask in range(1 << len(S)):
        yield "".join(S[i] for i in range(len(S)) if mask >> i & 1)


def is_pal(s):
    return s == s[::-1]


def is_double(s):
    return any(is_pal(s[:k]) and is_pal(s[k:]) for k in range(1, len(s)))


ok_a = ok_b = True
for _ in range(400):
    S = "".join(random.choice("ABC") for _ in range(random.randint(0, 11)))
    subs = list(subseqs(S))
    ok_a &= lps(S) == max(len(s) for s in subs if is_pal(s))
    ok_b &= double_pal(S) == max([len(s) for s in subs if is_double(s)] + [0])
check("F2 4(a): LPS(1, n) = brute force over all subsequences (400 random strings up to length 11)", ok_a)
check("F2 4(b): max over k of LPS(1,k) + LPS(k+1,n) = brute force over all subsequences", ok_b)
EX4 = "MAYBEDYNAMICPROGRAMMING"


def is_subseq(s, S):
    it = iter(S)
    return all(c in it for c in s)


check("F2 4: the handout's example gives 7 and 12", lps(EX4) == 7 and double_pal(EX4) == 12, f"{lps(EX4)}, {double_pal(EX4)}")
check("F2 4: NMRORMN and MAYBYAM are palindromic subsequences; MAYBYAMIRORI = MAYBYAM • IRORI a double-palindromic one",
      all(is_subseq(s, EX4) and is_pal(s) for s in ("NMRORMN", "MAYBYAM")) and is_subseq("MAYBYAMIRORI", EX4)
      and is_pal("MAYBYAM") and is_pal("IRORI"))


# Problem 5: largest complete internal subtree
def random_binary_tree(n):
    """A random binary tree with n nodes: (left, right) with None for a missing child; returns the root or None."""
    if n == 0:
        return None
    k = random.randint(0, n - 1)
    return [random_binary_tree(k), random_binary_tree(n - 1 - k)]


def complete_depth_page(t):
    best = [-1, None]

    def d(v):
        if v is None:
            return None
        dl, dr = d(v[0]), d(v[1])
        val = 1 + min(dl, dr) if dl is not None and dr is not None else 0
        if val > best[0]:
            best[0], best[1] = val, v
        return val

    d(t)
    return best[0]


def complete_depth_brute(t):
    nodes, parent = [], {}

    def collect(v, p):
        idx = len(nodes)
        nodes.append(v)
        parent[idx] = p
        for c in v:
            if c is not None:
                collect(c, idx)

    collect(t, None)
    children = {i: [j for j in parent if parent[j] == i] for i in range(len(nodes))}
    best = 0
    for r in range(1, len(nodes) + 1):
        for S in itertools.combinations(range(len(nodes)), r):
            S = set(S)
            roots = [v for v in S if parent[v] not in S]
            if len(roots) != 1:
                continue  # not connected
            root = roots[0]
            depth = {root: 0}
            stack = [root]
            ok = True
            leaf_depths = set()
            while stack:
                u = stack.pop()
                ch = [c for c in children[u] if c in S]
                if len(ch) == 1:
                    ok = False
                    break
                if not ch:
                    leaf_depths.add(depth[u])
                for c in ch:
                    depth[c] = depth[u] + 1
                    stack.append(c)
            if ok and len(leaf_depths) == 1:
                best = max(best, leaf_depths.pop())
    return best


ok = all(complete_depth_page(t) == complete_depth_brute(t) for t in (random_binary_tree(random.randint(1, 11)) for _ in range(200)))
check("F2 5: depth(v) = 1 + min(depth of children) agrees with brute force over all connected subgraphs (200 random trees, ≤ 11 nodes)", ok)


# Problem 6(a)
@functools.lru_cache(None)
def T4a(n):
    return 1 if n < 4 else 4 * T4a(n // 4) + n


@functools.lru_cache(None)
def T4b(n):
    return 1 if n < 4 else 4 * T4b(n // 4) + n * n


ns4 = [4 ** k for k in range(6, 18)]
check("F2 6(a)1: 4T(n/4) + n is Θ(n log n)", settles(ratios(T4a, lambda n: n * math.log(n), ns4), 0.03))
check("F2 6(a)2: 4T(n/4) + n² is Θ(n²), not n² log n (answer No, as in the Fall 2025 walkthrough)", settles(ratios(T4b, lambda n: n * n, ns4)))


def huh_rec(A, n):  # A[0..n], A[0] given a value so the recursion is defined
    @functools.lru_cache(None)
    def huh(i, j):
        if i < 0 or j > n:
            return 0
        return max(huh(i, j + 1), huh(i - 1, j), A[i] * A[j] + huh(i - 1, j + 1))

    return huh(n, 0)


def huh_iter(A, n, j_increasing):
    G = Guarded()
    get = lambda i, j: 0 if (i < 0 or j > n) else G[(i, j)]  # noqa: E731
    for i in range(0, n + 1):
        js = range(0, n + 1) if j_increasing else range(n, -1, -1)
        for j in js:
            G[(i, j)] = max(get(i, j + 1), get(i - 1, j), A[i] * A[j] + get(i - 1, j + 1))
    return G.bad, G.d[(n, 0)]


A = [random.randint(-5, 5) for _ in range(8)]
bad_inc, _ = huh_iter(A, 7, True)
bad_dec, val = huh_iter(A, 7, False)
check("F2 6(a)5: increasing j reads Huh(i, j+1) before it is written; decreasing j does not and matches the recursion",
      bad_inc > 0 and bad_dec == 0 and val == huh_rec(A, 7))


# 6(b): Professor Canard's reduction
def waddle(m, x):
    if m == "hang":
        return "hang"
    return "reject" if x == "LEMONADE" else "accept"


def in_duck(machine):
    return machine("GRAPES") == "accept" and machine("LEMONADE") == "reject"


rows = {m: in_duck(lambda x, m=m: waddle(m, x)) for m in ("accept", "reject", "hang")}
check("F2 6(b): M accepts w ⟹ WaddleAway accepts GRAPES; M diverges ⟹ WaddleAway hangs on GRAPES (does not reject)",
      waddle("accept", "GRAPES") == "accept" and waddle("hang", "GRAPES") == "hang")
check("F2 6(b): DecideHalt accepts exactly when M halts on w (accepts or rejects): the reduction is correct",
      rows == {"accept": True, "reject": True, "hang": False})


# 7(a)2: a decider for L* from a decider for L
def star_member(w, inL):
    n = len(w)
    ok = [True] + [False] * n
    for j in range(1, n + 1):
        ok[j] = any(ok[i] and inL(w[i:j]) for i in range(j))
    return ok[n]


def star_brute(w, L):
    if w == "":
        return True
    return any(all(p in L for p in parts) for parts in splits(w))


def splits(w):
    for cuts in range(1 << max(len(w) - 1, 0)):
        parts, last = [], 0
        for i in range(1, len(w)):
            if cuts >> (i - 1) & 1:
                parts.append(w[last:i])
                last = i
        parts.append(w[last:])
        yield parts


ok = True
for _ in range(60):
    L = {w for w in strings("01", 3) if random.random() < 0.3}
    ok &= all(star_member(w, lambda x: x in L) == star_brute(w, L) for w in strings("01", 7))
check("F2 7(a)2: the prefix dynamic program decides L* from a decider for L (60 random finite L, all strings ≤ 7)", ok)
red = lambda x: "1" if x == "0" else "0"  # noqa: E731  # a reduction from A = {0} to B = {1}
check("F2 7(b): x ↦ (1 if x = 0 else 0) reduces A = {0} to B = {1}, and A ∩ B = ∅",
      all((x == "0") == (red(x) == "1") for x in strings("01", 6)) and not ({"0"} & {"1"}))

# =====================================================================================================================
print("=" * 30, "Practice final 3", "=" * 30)


@functools.lru_cache(None)
def T8(n):
    return 1 if n < 2 else 8 * T8(n // 2) + n * n


@functools.lru_cache(None)
def T2_8(n):
    return 1 if n < 8 else 2 * T2_8(n // 8) + n * n


ns2 = [2 ** k for k in range(10, 40, 3)]
check("F3 2(a)1: 8T(n/2) + n² is Θ(n³), not O(n²)", settles(ratios(T8, lambda n: n ** 3, ns2)) and T8(2 ** 30) / 2 ** 60 > 1e6)
check("F3 2(a)2: 2T(n/8) + n² is Θ(n²)", settles(ratios(T2_8, lambda n: n * n, [8 ** k for k in range(4, 16)])))


def what_cycle(n):
    """Does What(i, j) depend on itself through other entries?  Search the dependency graph from (0, 0)."""
    def deps(i, j):
        for a, b in ((i, j - 1), (i - 1, j), (i + 1, j + 1)):
            if 0 <= a <= n and 0 <= b <= n:
                yield a, b

    color = {}

    def dfs(v):
        color[v] = 1
        for u in deps(*v):
            if color.get(u) == 1 or (u not in color and dfs(u)):
                return True
        color[v] = 2
        return False

    return any(dfs((i, j)) for i in range(n + 1) for j in range(n + 1) if (i, j) not in color)


check("F3 2(a)5: What has a cyclic dependency, (i,j) → (i+1,j+1) → (i+1,j) → (i,j), so no evaluation order exists", what_cycle(3))


def all_digraphs(n):
    pairs = [(u, v) for u in range(n) for v in range(n) if u != v]
    for mask in range(1 << len(pairs)):
        yield n, {p for i, p in enumerate(pairs) if mask >> i & 1}


def is_dag(n, E):
    indeg = [0] * n
    for u, v in E:
        indeg[v] += 1
    q = [v for v in range(n) if indeg[v] == 0]
    order = []
    while q:
        u = q.pop()
        order.append(u)
        for a, b in E:
            if a == u:
                indeg[b] -= 1
                if indeg[b] == 0:
                    q.append(b)
    return len(order) == n, order


def dir_ham_path(n, E):
    return any(all((p[i], p[i + 1]) in E for i in range(n - 1)) for p in itertools.permutations(range(n)))


ok = True
for n in range(1, 5):
    for g in all_digraphs(n):
        dag, order = is_dag(*g)
        if dag:
            page = all((order[i], order[i + 1]) in g[1] for i in range(n - 1))
            ok &= (page == dir_ham_path(*g))
check("F3 2(b)2: a dag has a Hamiltonian path iff consecutive vertices of a topological order are joined (all dags, n ≤ 4)", ok)


# Problem 3: is L(M) infinite?
def infinite_page(M):
    Q = M.states
    succ = {q: {M.delta(q, a) for a in M.alphabet} for q in Q}
    pred = {q: set() for q in Q}
    for q in Q:
        for r in succ[q]:
            pred[r].add(q)

    def reach(srcs, nbr):
        seen, stack = set(srcs), list(srcs)
        while stack:
            u = stack.pop()
            for v in nbr[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        return seen

    useful = reach([M.start], succ) & reach(list(M.accepting), pred)
    color = {}

    def dfs(u):  # cycle detection in the subgraph induced on the useful states
        color[u] = 1
        for v in succ[u]:
            if v in useful and (color.get(v) == 1 or (v not in color and dfs(v))):
                return True
        color[u] = 2
        return False

    return any(dfs(q) for q in useful if q not in color)


def infinite_brute(M):
    n = len(M.states)
    return any(M.accepts(w) for w in strings("01", 2 * n - 1, n))  # a string of length in [n, 2n−1] exists iff infinite


ok, inf_count = True, 0
for _ in range(500):
    n = random.randint(1, 6)
    delta = {(q, a): random.randrange(n) for q in range(n) for a in "01"}
    acc = [q for q in range(n) if random.random() < 0.3]
    M = DFA("01", list(range(n)), 0, acc, delta)
    a = infinite_page(M)
    inf_count += a
    ok &= (a == infinite_brute(M))
check("F3 3: reachable ∩ co-reachable states contain a cycle ⟺ L(M) is infinite (500 random DFAs, ≤ 6 states)", ok, f"{inf_count} infinite")


# Problem 4: dominoes
def domino_dp(P):
    n = len(P[0])
    col = [P[0][i] + P[1][i] for i in range(n)]
    best = [0] * (n + 2)
    best[n] = 0
    best[n - 1] = col[n - 1]
    for i in range(n - 2, -1, -1):
        best[i] = max(col[i] + best[i + 1], -(col[i] + col[i + 1]) + best[i + 2])
    return best[0]


def all_tiling_values(P):
    n = len(P[0])
    out = []

    def go(i, val):
        if i == n:
            out.append(val)
            return
        go(i + 1, val + P[0][i] + P[1][i])  # one vertical domino
        if i + 1 < n:
            go(i + 2, val - (P[0][i] + P[0][i + 1] + P[1][i] + P[1][i + 1]))  # two horizontal dominoes
    go(0, 0)
    return out


EX_D = [[5, 2, -3, 2, -7, 3], [1, -6, 0, -1, 4, -2]]
vals = all_tiling_values(EX_D)
check("F3 4: the example: optimum 16, and −6 and 2 are values of tilings", domino_dp(EX_D) == 16 and max(vals) == 16 and -6 in vals and 2 in vals)
ok = True
for _ in range(400):
    n = random.randint(1, 12)
    P = [[random.randint(-9, 9) for _ in range(n)] for _ in range(2)]
    ok &= domino_dp(P) == max(all_tiling_values(P))
check("F3 4: the dynamic program = the best of all tilings (400 random grids, n ≤ 12)", ok)
check("F3 4: a 2×n grid has F(n+1) tilings (n = 12: 233)", len(all_tiling_values([[0] * 12, [0] * 12])) == 233)


# Problem 5(a): colorful vertex cover
def vertex_cover_min(n, E):
    for r in range(n + 1):
        for S in itertools.combinations(range(n), r):
            if all(u in S or v in S for u, v in E):
                return r
    return n


def colorful_vc(n, E, red, k):
    for r in range(0, k + 1, 2):
        for S in itertools.combinations(range(n), r):
            Sset = set(S)
            if all(u in Sset or v in Sset for u, v in E) and 2 * sum(1 for v in S if v in red) == r:
                return True
    return False


ok, yes = True, 0
for g in [g for n in range(1, 5) for g in all_graphs(n)] + [random_graph(5, 0.5) for _ in range(40)]:
    n, E = g
    mvc = vertex_cover_min(n, E)
    for k in range(0, n + 1):
        red = set(range(n))  # the page: every vertex of G red, plus n isolated blue vertices; budget 2k
        yes += mvc <= k
        ok &= ((mvc <= k) == colorful_vc(2 * n, E, red, 2 * k))
check("F3 5(a): G has a vertex cover of size ≤ k ⟺ G (red) plus n isolated blue vertices has a colorful cover of size ≤ 2k", ok,
      f"{yes} yes-instances")


# Problem 5(b): rainbow Hamiltonian cycle
def dir_ham_cycle(n, E):
    if n == 1:
        return False
    return any(all((c[i], c[(i + 1) % n]) in E for i in range(n)) for c in ((0,) + p for p in itertools.permutations(range(1, n))))


def rainbow_ham_cycle(n, E, color):
    if n == 1:
        return False
    for p in itertools.permutations(range(1, n)):
        c = (0,) + p
        es = [(c[i], c[(i + 1) % n]) for i in range(n)]
        if all(e in E for e in es) and all(color[es[i]] != color[es[(i + 1) % n]] for i in range(n)):
            return True
    return False


def reduce_rainbow(n, E):  # v ↦ v_in = 2v, v_out = 2v+1; red edge v_in → v_out, blue edge u_out → v_in for u → v
    E2, color = set(), {}
    for v in range(n):
        E2.add((2 * v, 2 * v + 1))
        color[(2 * v, 2 * v + 1)] = "red"
    for u, v in E:
        E2.add((2 * u + 1, 2 * v))
        color[(2 * u + 1, 2 * v)] = "blue"
    return 2 * n, E2, color


ok, yes = True, 0
cases = [g for n in range(1, 4) for g in all_digraphs(n)] + [(4, {(u, v) for u in range(4) for v in range(4) if u != v and random.random() < 0.45}) for _ in range(60)]
for g in cases:
    h = dir_ham_cycle(*g)
    yes += h
    ok &= (h == rainbow_ham_cycle(*reduce_rainbow(*g)))
check("F3 5(b): G has a directed Hamiltonian cycle ⟺ the split graph has a rainbow Hamiltonian cycle (all digraphs n ≤ 3, 60 random n = 4)",
      ok, f"{yes} yes-instances")


# Problem 6: uphill-then-downhill hike
def hike_page(H, s, t, delta):
    n = len(H)
    pts = [(i, j) for i in range(n) for j in range(n)]

    def nbrs(p):
        i, j = p
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < n and 0 <= b < n and abs(H[a][b] - H[i][j]) <= delta:
                yield (a, b)

    order = sorted(pts, key=lambda p: H[p[0]][p[1]])  # increasing elevation: a topological order of the uphill dag
    up = {p: -INF for p in pts}
    up[s] = 0
    for p in order:
        for q in nbrs(p):
            if H[q[0]][q[1]] > H[p[0]][p[1]] and up[p] > -INF:
                up[q] = max(up[q], up[p] + 1)
    down = {p: -INF for p in pts}  # longest downhill path from p to t = longest uphill path from t to p
    down[t] = 0
    for p in order:
        for q in nbrs(p):
            if H[q[0]][q[1]] > H[p[0]][p[1]] and down[p] > -INF:
                down[q] = max(down[q], down[p] + 1)
    return max(up[p] + down[p] for p in pts)


def hike_brute(H, s, t, delta):
    n = len(H)
    best = -INF

    def nbrs(p):
        i, j = p
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < n and 0 <= b < n and abs(H[a][b] - H[i][j]) <= delta:
                yield (a, b)

    def walk(p, steps, phase):  # phase 0: still climbing; phase 1: descending
        nonlocal best
        if p == t:
            best = max(best, steps)
        for q in nbrs(p):
            hp, hq = H[p[0]][p[1]], H[q[0]][q[1]]
            if phase == 0 and hq > hp:
                walk(q, steps + 1, 0)
            if hq < hp:
                walk(q, steps + 1, 1)

    walk(s, 0, 0)
    return best


ok, found = True, 0
for _ in range(400):
    n = random.randint(2, 4)
    H = [[random.randint(0, 6) for _ in range(n)] for _ in range(n)]
    s, t = (random.randrange(n), random.randrange(n)), (random.randrange(n), random.randrange(n))
    d = random.randint(1, 4)
    a, b = hike_page(H, s, t, d), hike_brute(H, s, t, d)
    found += a > -INF
    ok &= a == b
check("F3 6: max over peaks p of Up(p) + Down(p) = brute force over all up-then-down walks (400 random grids, n ≤ 4)", ok, f"{found} with a hike")

# Problem 7
D7a3 = DFA("01", ["ok", "owe1", "dead"], "ok", ["ok"],
           {("ok", "1"): "ok", ("ok", "0"): "owe1", ("owe1", "1"): "ok", ("owe1", "0"): "dead", ("dead", "0"): "dead", ("dead", "1"): "dead"})
La3 = lambda w: all(i + 1 < len(w) and w[i + 1] == "1" for i, c in enumerate(w) if c == "0")  # noqa: E731
check("F3 7(a): the DFA and (1 + 01)* both describe L_a (all strings up to length 14, and exact equivalence)",
      first_difference(D7a3.accepts, La3, "01", 14) is None and D7a3.equivalent(Regex("(1+01)*", alphabet="01").dfa()))
check("F3 7(a): the handout's examples", all(La3(w) for w in ("010111", "1111", "")) and not any(La3(w) for w in ("001100", "1111110")))
Lb3 = lambda w: all(a < b for a, b in zip(runs(w), runs(w)[1:]))  # noqa: E731
check("F3 7(b): the handout's examples", all(Lb3(w) for w in ("0110001111", "1100000", "000", "")) and not any(Lb3(w) for w in ("000111", "100011")))
ok = all(Lb3("0" * i + "1" * j) and not Lb3("0" * j + "1" * j) for i in range(15) for j in range(15) if i < j)
check("F3 7(b): fooling set 0*: for i < j the suffix 1^j puts 0^i in L_b and 0^j out of it (all i < j < 15)", ok)

print()
print("ALL OK" if not FAIL else f"{len(FAIL)} FAILED: {FAIL}")
