#!/usr/bin/env python3
"""Checks for content/0-toolkit/11-np-hardness-moves.md (NP-hardness: triggers, graph moves, worked problems).

Every reduction worked on the page is run on all small graphs and compared with an exhaustive search of both
problems, and every "H = G fails" example on the page is confirmed:
  * IndependentSet -> HighDegreeIndependentSet (k pendant vertices on every vertex), Lab 13b #2;
  * Clique -> HalfClique (n - k universal vertices, k isolated vertices), Lab 13b #3;
  * HamCycle -> FigureEight (two copies glued at one vertex, l = n), Lab 13b #1;
  * HamCycle -> TonianCycle (n isolated vertices; also two disjoint copies), Lab 13a #2;
  * 3Color -> 4Color and 5Color (apex vertices), Lab 13a #1;
  * 3Color -> Balanced3Color (2n isolated vertices; also three disjoint copies), Lab 14a #1;
  * IndependentSet -> TriangleFree (a new vertex on every edge, k + m), Homework 11 1(b);
  * HamPath -> HamCycle (one vertex joined to everything), the path/cycle conversion in the moves table.
The practice-final reductions the page links to are checked by exams_final.py, the dandelion by hw11.py."""
import itertools
import random

random.seed(12102026)
FAIL = []


def check(name, cond, detail=""):
    print(("OK   " if cond else "FAIL ") + name + (f"  [{detail}]" if detail != "" else ""))
    if not cond:
        FAIL.append(name)


def all_graphs(n):
    pairs = list(itertools.combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        yield [p for i, p in enumerate(pairs) if mask >> i & 1]


def adj(N, E):
    a = [set() for _ in range(N)]
    for u, v in E:
        a[u].add(v)
        a[v].add(u)
    return a


def has_is(N, E, k, allowed=None):
    a = adj(N, E)
    verts = range(N) if allowed is None else allowed
    return any(all(v not in a[u] for u, v in itertools.combinations(S, 2)) for S in itertools.combinations(verts, k))


def clique_number(N, E):
    a = adj(N, E)
    best = 0
    for S in range(1 << N):
        vs = [v for v in range(N) if S >> v & 1]
        if len(vs) > best and all(v in a[u] for u, v in itertools.combinations(vs, 2)):
            best = len(vs)
    return best


def longest_cycle(N, E):
    """Number of vertices of a longest simple cycle (0 if there is none)."""
    a = adj(N, E)
    best = 0

    def dfs(start, v, seen, length):
        nonlocal best
        for w in a[v]:
            if w == start and length >= 3:
                best = max(best, length)
            elif w not in seen and w > start:
                seen.add(w)
                dfs(start, w, seen, length + 1)
                seen.discard(w)

    for s in range(N):
        dfs(s, s, {s}, 1)
    return best


def ham_cycle(N, E):
    return N >= 3 and longest_cycle(N, E) == N


def ham_path(N, E):
    a = adj(N, E)
    if N <= 1:
        return N == 1
    return any(all(p[i + 1] in a[p[i]] for i in range(N - 1)) for p in itertools.permutations(range(N)))


def colorable(N, E, k):
    a = adj(N, E)
    col = [-1] * N

    def go(v):
        if v == N:
            return True
        for c in range(k):
            if all(col[u] != c for u in a[v]):
                col[v] = c
                if go(v + 1):
                    return True
                col[v] = -1
        return False

    return go(0)


def balanced3(N, E):
    """Is there a proper 3-coloring with exactly N/3 vertices of each color?"""
    if N % 3:
        return False
    a = adj(N, E)
    col = [-1] * N
    cnt = [0, 0, 0]
    cap = N // 3

    def go(v):
        if v == N:
            return True
        for c in range(3):
            if cnt[c] < cap and all(col[u] != c for u in a[v]):
                col[v] = c
                cnt[c] += 1
                if go(v + 1):
                    return True
                cnt[c] -= 1
                col[v] = -1
        return False

    return go(0)


def disjoint_copies(N, E, c):
    return c * N, [(u + i * N, v + i * N) for i in range(c) for u, v in E]


# ---------------------------------------------------------------- 1. high-degree independent set
def hdis_H(n, E, k):
    E2 = list(E)
    N = n
    for v in range(n):
        for _ in range(k):
            E2.append((v, N))
            N += 1
    return N, E2


def has_hdis(N, E, k):
    a = adj(N, E)
    return has_is(N, E, k, [v for v in range(N) if len(a[v]) >= k])


bad = []
cnt = 0
for n in range(1, 6):
    for E in all_graphs(n):
        for k in range(2, n + 1):
            cnt += 1
            if has_is(n, E, k) != has_hdis(*hdis_H(n, E, k), k):
                bad.append((n, E, k))
check(f"HighDegreeIS: G has an independent set of size k <=> H (k pendants per vertex) has one with all degrees >= k ({cnt} cases, n <= 5, 2 <= k <= n)", not bad, bad[:2] or "")
P3 = [(0, 1), (1, 2)]
check("HighDegreeIS, H = G fails: the path a-b-c has the independent set {a, c} (k = 2), but both have degree 1", has_is(3, P3, 2) and not has_hdis(3, P3, 2))
check("HighDegreeIS: in H the pendant vertices have degree 1 and every vertex of G has degree >= k",
      all(len(adj(*hdis_H(4, E, 3))[v]) >= 3 for E in all_graphs(4) for v in range(4))
      and all(len(adj(*hdis_H(4, E, 3))[v]) == 1 for E in list(all_graphs(4))[:8] for v in range(4, 16)))

# ---------------------------------------------------------------- 2. half-clique
def half_H(n, E, k):
    """n - k universal vertices X (joined to V and to each other), k isolated vertices Z."""
    X = list(range(n, 2 * n - k))
    E2 = list(E) + [(v, x) for x in X for v in range(n)] + list(itertools.combinations(X, 2))
    return 2 * n, E2


bad = []
cnt = 0
for n in range(2, 6):
    for E in all_graphs(n):
        cg = clique_number(n, E)
        for k in range(1, n + 1):
            cnt += 1
            N, E2 = half_H(n, E, k)
            if (cg >= k) != (clique_number(N, E2) >= n):
                bad.append((n, E, k))
check(f"HalfClique: G has a clique of size k <=> H (n-k universal, k isolated, 2n vertices) has a clique of size n ({cnt} cases, 2 <= n <= 5)", not bad, bad[:2] or "")
E4 = [(0, 1)]
check("HalfClique, H = G fails: one edge plus two isolated vertices (n = 4) has a clique on half its vertices but none of size k = 3",
      clique_number(4, E4) >= 2 and clique_number(4, E4) < 3)
check("HalfClique, the counts: k + (n - k) = n and n + (n - k) + k = 2n", all(k + (n - k) == n and n + (n - k) + k == 2 * n for n in range(1, 9) for k in range(1, n + 1)))

# ---------------------------------------------------------------- 3. figure eight
def glue_H(n, E):
    """Two copies of G sharing vertex 0: copy 1 is 0..n-1, copy 2 maps v > 0 to n - 1 + v."""
    f = lambda v: 0 if v == 0 else n - 1 + v
    return 2 * n - 1, list(E) + [(f(u), f(v)) for u, v in E]


def has_fig8(N, E, l):
    """Two cycles with l vertices each sharing exactly one vertex, for some size >= l."""
    a = adj(N, E)

    def cyc(vs):
        idx = {v: i for i, v in enumerate(vs)}
        return ham_cycle(len(vs), [(idx[u], idx[v]) for u in vs for v in a[u] if v in idx and u < v])

    for size in range(max(l, 3), N + 1):
        if 2 * size - 1 > N:
            break
        for c in range(N):
            rest = [v for v in range(N) if v != c]
            for A in itertools.combinations(rest, size - 1):
                if not cyc([c] + list(A)):
                    continue
                rest2 = [v for v in rest if v not in A]
                for B in itertools.combinations(rest2, size - 1):
                    if cyc([c] + list(B)):
                        return True
    return False


bad = []
cnt = 0
for n in range(1, 6):
    for E in all_graphs(n):
        cnt += 1
        if ham_cycle(n, E) != has_fig8(*glue_H(n, E), n):
            bad.append((n, E))
check(f"FigureEight: G has a Hamiltonian cycle <=> H (two copies glued at one vertex) has a figure eight of size >= n ({cnt} graphs, n <= 5)", not bad, bad[:2] or "")
C4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
check("FigureEight, H = G fails: a 4-cycle has a Hamiltonian cycle and no figure eight of size 4 (that needs 7 vertices)", ham_cycle(4, C4) and not has_fig8(4, C4, 4))
check("FigureEight: H has 2n - 1 vertices, the number of vertices of a figure eight of size n", all(glue_H(n, [])[0] == 2 * n - 1 for n in range(1, 8)))

# ---------------------------------------------------------------- 4. tonian cycle
def tonian(N, E):
    return N > 0 and 2 * longest_cycle(N, E) >= N and longest_cycle(N, E) >= 3


bad_iso, bad_copy = [], []
cnt = 0
for n in range(1, 6):
    for E in all_graphs(n):
        cnt += 1
        if ham_cycle(n, E) != tonian(2 * n, E):
            bad_iso.append((n, E))
        if ham_cycle(n, E) != tonian(*disjoint_copies(n, E, 2)):
            bad_copy.append((n, E))
check(f"Tonian: G has a Hamiltonian cycle <=> G plus n isolated vertices has a cycle through at least half its vertices ({cnt} graphs, n <= 5)", not bad_iso, bad_iso[:2] or "")
check(f"Tonian: the same with two disjoint copies of G ({cnt} graphs)", not bad_copy, bad_copy[:2] or "")
TP = [(0, 1), (1, 2), (2, 0), (2, 3)]
check("Tonian, H = G fails: a triangle with a pendant vertex has a cycle through 3 of its 4 vertices and no Hamiltonian cycle", tonian(4, TP) and not ham_cycle(4, TP))

# ---------------------------------------------------------------- 5. apex: 3Color -> kColor
def apex_H(n, E, extra):
    N = n + extra
    return N, list(E) + [(v, a) for a in range(n, N) for v in range(a)]


bad = []
cnt = 0
for n in range(1, 6):
    for E in all_graphs(n):
        c3 = colorable(n, E, 3)
        for k in (4, 5):
            cnt += 1
            if c3 != colorable(*apex_H(n, E, k - 3), k):
                bad.append((n, E, k))
check(f"Apex: G is 3-colorable <=> G plus k - 3 apex vertices is k-colorable, k = 4, 5 ({cnt} cases, n <= 5)", not bad, bad[:2] or "")
K4 = list(itertools.combinations(range(4), 2))
check("Apex, H = G fails: K4 is 4-colorable and not 3-colorable", colorable(4, K4, 4) and not colorable(4, K4, 3))

# ---------------------------------------------------------------- 6. balanced 3-coloring
bad_iso, bad_copy = [], []
cnt = 0
for n in range(1, 5):
    for E in all_graphs(n):
        cnt += 1
        c3 = colorable(n, E, 3)
        if c3 != balanced3(3 * n, E):                       # 2n isolated vertices: same edges on 3n vertices
            bad_iso.append((n, E))
        if c3 != balanced3(*disjoint_copies(n, E, 3)):
            bad_copy.append((n, E))
for _ in range(60):                                          # random graphs on 5 vertices
    E = [p for p in itertools.combinations(range(5), 2) if random.random() < 0.6]
    cnt += 1
    c3 = colorable(5, E, 3)
    if c3 != balanced3(15, E):
        bad_iso.append((5, E))
    if c3 != balanced3(*disjoint_copies(5, E, 3)):
        bad_copy.append((5, E))
check(f"Balanced3Color: G is 3-colorable <=> G plus 2n isolated vertices has a balanced 3-coloring ({cnt} graphs, n <= 5)", not bad_iso, bad_iso[:2] or "")
check(f"Balanced3Color: the same with three disjoint copies of G ({cnt} graphs)", not bad_copy, bad_copy[:2] or "")
STAR = [(0, i) for i in range(1, 6)]
check("Balanced3Color, H = G fails: the star with 5 leaves (6 vertices) is 3-colorable and has no balanced 3-coloring", colorable(6, STAR, 3) and not balanced3(6, STAR))

# ---------------------------------------------------------------- 7. triangle-free set (HW11 1(b))
def tri_H(n, E):
    return n + len(E), list(E) + [(u, n + i) for i, (u, v) in enumerate(E)] + [(v, n + i) for i, (u, v) in enumerate(E)]


def max_tri_free(N, E):
    a = adj(N, E)
    best = 0
    for S in range(1 << N):
        vs = [v for v in range(N) if S >> v & 1]
        if len(vs) > best and not any(v in a[u] and w in a[u] and w in a[v] for u, v, w in itertools.combinations(vs, 3)):
            best = len(vs)
    return best


def max_is(N, E):
    return max(k for k in range(N + 1) if has_is(N, E, k))


bad = []
cnt = 0
for n in range(1, 5):
    for E in all_graphs(n):
        cnt += 1
        N, E2 = tri_H(n, E)
        if max_tri_free(N, E2) != max_is(n, E) + len(E):
            bad.append((n, E))
check(f"TriangleFree: the largest triangle-free set of H (a new vertex on every edge) has size alpha(G) + m ({cnt} graphs, n <= 4)", not bad, bad[:2] or "")
TRI = [(0, 1), (1, 2), (0, 2)]
check("TriangleFree, H = G fails: in a single edge both endpoints form a triangle-free set of size 2, but the largest independent set has size 1",
      max_tri_free(2, [(0, 1)]) == 2 and max_is(2, [(0, 1)]) == 1)

# ---------------------------------------------------------------- 8. path <-> cycle
bad = []
cnt = 0
for n in range(1, 6):
    for E in all_graphs(n):
        cnt += 1
        if ham_path(n, E) != (ham_cycle(*apex_H(n, E, 1)) if n >= 2 else True):
            bad.append((n, E))
check(f"HamPath -> HamCycle: G (n >= 2) has a Hamiltonian path <=> G plus one vertex joined to everything has a Hamiltonian cycle ({cnt} graphs, n <= 5)", not bad, bad[:2] or "")

# ---------------------------------------------------------------- the two rules of thumb in the moves table
bad = []
for n in range(1, 6):
    for E in all_graphs(n):
        comp = [p for p in itertools.combinations(range(n), 2) if p not in E]
        if clique_number(n, E) != max_is(n, comp):
            bad.append((n, E))
check("Complement: the largest clique of G is the largest independent set of the complement (all graphs, n <= 5)", not bad, bad[:2] or "")
bad = []
for n in range(1, 6):
    for E in all_graphs(n):
        a = adj(n, E)
        vc = min(len(S) for r in range(n + 1) for S in itertools.combinations(range(n), r) if all(u in S or v in S for u, v in E))
        if vc != n - max_is(n, E):
            bad.append((n, E))
check("Same graph, new number: the smallest vertex cover has n - alpha(G) vertices (all graphs, n <= 5)", not bad, bad[:2] or "")

print()
print("ALL OK" if not FAIL else f"{len(FAIL)} FAILED: {FAIL}")
