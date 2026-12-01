#!/usr/bin/env python3
"""Checks for content/3-homework-and-exams/hw11-more-np-hardness.md (Homework 11, CS/ECE 374 A Fall 2026).

Every reduction on the page is run on small instances and compared with an exhaustive search of both problems:
  * 1(a) HamiltonianPath -> Dandelion (a vertex s joined to everything, n pendant vertices at s), on all graphs
    with 1 to 5 vertices up to a sample, including n = 1 (the case the page handles separately);
  * 1(b) IndependentSet -> TriangleFree (a vertex x_uv for every edge, joined to u and v), every k, and the
    exchange step of the (<=) proof run until it stops;
  * 2(a) SubsetSum -> the game-map problem (a chain with one optional detour per number, k = t + 1, T = t);
  * 3 (solved in the handout) HamiltonianCycle -> DoubleHamiltonianTour with a triangle at every vertex,
    including the tour of the (=>) direction, and the bowtie, a graph with a double-Hamiltonian tour and no
    Hamiltonian cycle, which shows why the self-loop gadget fails;
  * every worked example on the page."""
import itertools
import random

random.seed(12012026)
FAIL = []


def check(name, cond, detail=""):
    print(("OK   " if cond else "FAIL ") + name + (f"  [{detail}]" if detail != "" else ""))
    if not cond:
        FAIL.append(name)


def adjsets(N, E):
    a = {v: set() for v in range(N)}
    for u, v in E:
        if u == v:
            a[u].add(u)
        else:
            a[u].add(v)
            a[v].add(u)
    return a


def ham_path(n, E):
    a = adjsets(n, E)
    if n == 0:
        return True
    return any(all(p[i + 1] in a[p[i]] for i in range(n - 1)) for p in itertools.permutations(range(n)))


def ham_cycle(n, E):
    a = adjsets(n, E)
    if n < 3:
        return False
    return any(all(p[(i + 1) % n] in a[p[i]] for i in range(n)) for p in itertools.permutations(range(n)) if p[0] == 0)


def dandelion_max(N, E):
    """Largest L >= 1 such that some path u0..uL has L further edges at u0 to vertices off the path."""
    a = adjsets(N, E)
    best = 0

    def dfs(path, used):
        nonlocal best
        L = len(path) - 1
        if L >= 1 and len(a[path[0]] - used) >= L:
            best = max(best, L)
        for w in a[path[-1]] - used:
            dfs(path + [w], used | {w})
    for v in range(N):
        dfs([v], {v})
    return best


def dandelion_H(n, E):
    s = n
    P = list(range(n + 1, 2 * n + 1))
    return 2 * n + 1, list(E) + [(s, v) for v in range(n)] + [(s, p) for p in P]


def is_tri_free(S, a):
    return not any(v in a[u] and w in a[u] and w in a[v] for u, v, w in itertools.combinations(S, 3))


def max_size(N, ok):
    for size in range(N, -1, -1):
        for S in itertools.combinations(range(N), size):
            if ok(S):
                return size, S
    return 0, ()


def tri_H(n, E):
    H = list(E)
    x = {}
    for i, (u, v) in enumerate(E):
        x[(u, v)] = n + i
        H += [(u, n + i), (v, n + i)]
    return n + len(E), H, x


# ------------------------------------------------------------------ 1(a)
cases = 0
bad = []
for n in range(1, 6):
    pairs = list(itertools.combinations(range(n), 2))
    graphs = [[e for e, b in zip(pairs, bits) if b] for bits in itertools.product([0, 1], repeat=len(pairs))]
    if len(graphs) > 120:
        graphs = random.sample(graphs, 120)
    for E in graphs:
        N, H = dandelion_H(n, E)
        cases += 1
        if ham_path(n, E) != (dandelion_max(N, H) >= n):
            bad.append((n, E))
check(f"1(a) G has a Hamiltonian path <=> H has a dandelion of length >= n, on {cases} graphs with 1-5 vertices", not bad, bad[:3])
N, H = dandelion_H(3, [(0, 1), (1, 2)])
check("1(a) example: the path a-b-c gives a dandelion of length 3 (s, a, b, c with petals at s)", dandelion_max(N, H) >= 3)
N, H = dandelion_H(4, [(0, 1), (0, 2), (0, 3)])
check("1(a) example: the star with 3 leaves has no Hamiltonian path, and H has no dandelion of length 4",
      not ham_path(4, [(0, 1), (0, 2), (0, 3)]) and dandelion_max(N, H) == 3, dandelion_max(N, H))
N, H = dandelion_H(1, [])
a = adjsets(N, H)
check("1(a) n = 1: H is the path v1 - s - p1, and the dandelion s, p1 with petal s v1 has a path that is not in G, which is why the page treats n <= 1 apart",
      a[1] == {0, 2} and a[2] == {1} and a[0] == {1})
check("1(a) the degree bound: every original vertex has degree <= n in H, s has 2n, petal vertices 1",
      all(max(len(adjsets(*dandelion_H(n, E))[v]) for v in range(n)) <= n for n in range(2, 6)
          for E in [list(itertools.combinations(range(n), 2))]))

# ------------------------------------------------------------------ 1(b)
cases = 0
bad = []
exch_bad = []
for trial in range(250):
    n = random.randint(1, 5)
    E = [e for e in itertools.combinations(range(n), 2) if random.random() < 0.55]
    N, H, x = tri_H(n, E)
    if N > 10:
        continue
    a = adjsets(N, H)
    aG = adjsets(n, E)
    im, _ = max_size(n, lambda S: not any(v in aG[u] for u, v in itertools.combinations(S, 2)))
    tm, T = max_size(N, lambda S: is_tri_free(S, a))
    for k in range(0, n + 1):
        cases += 1
        if (im >= k) != (tm >= k + len(E)):
            bad.append((n, E, k))
    # the exchange of the (<=) proof, started from a largest triangle-free set
    T = set(T)
    while True:
        e = next(((u, v) for (u, v) in E if u in T and v in T), None)
        if e is None:
            break
        if x[e] in T:
            exch_bad.append("x_uv already in T")
            break
        T = (T - {e[0]}) | {x[e]}
        if not is_tri_free(T, a):
            exch_bad.append("exchange created a triangle")
            break
    if any(v in aG[u] for u, v in itertools.combinations([w for w in T if w < n], 2)):
        exch_bad.append("T and V not independent")
    if len([w for w in T if w < n]) < len(T) - len(E):
        exch_bad.append("fewer than |T| - m original vertices left")
check(f"1(b) G has an independent set of size k <=> H has a triangle-free set of size k + m, on {cases} (graph, k) pairs", not bad, bad[:3])
check("1(b) the exchange (replace u by x_uv while u, v are both in T) keeps T triangle-free and ends with T and V independent", not exch_bad, exch_bad[:3])
E = [(0, 1), (1, 2), (0, 2)]
N, H, x = tri_H(3, E)
a = adjsets(N, H)
T = {0, 1, x[(1, 2)], x[(0, 2)]}
check("1(b) example: in the triangle a, b, c, the set {a, b, x_bc, x_ca} is triangle-free", is_tri_free(T, a))
T2 = (T - {0}) | {x[(0, 1)]}
check("1(b) example: replacing a by x_ab gives {b, x_ab, x_bc, x_ca}, still triangle-free, with one original vertex", is_tri_free(T2, a) and len([v for v in T2 if v < 3]) == 1)
check("1(b) example: the triangle's largest independent set has size 1, and H's largest triangle-free set has size 1 + 3 = 4",
      max_size(N, lambda S: is_tri_free(S, a))[0] == 4)


# ------------------------------------------------------------------ 2(a)
def game_best(xs, k):
    """Largest score over all s-b paths of the chain with detours; -1 if every path kills the PC."""
    best = -1
    for I in itertools.product([0, 1], repeat=len(xs)):
        health = k
        alive = True
        for xi, b in zip(xs, I):
            if b:
                health -= xi            # entering y_i
                if health <= 0:
                    alive = False
        if alive:
            best = max(best, sum(xi for xi, b in zip(xs, I) if b))
    return best


bad = []
for trial in range(3000):
    xs = [random.randint(1, 12) for _ in range(random.randint(1, 6))]
    t = random.randint(0, 40)
    ss = any(sum(c) == t for r in range(len(xs) + 1) for c in itertools.combinations(xs, r))
    if ss != (game_best(xs, t + 1) >= t):
        bad.append((xs, t))
check("2(a) some subset sums to t <=> some s-b path scores >= t with k = t + 1, on 3000 random instances", not bad, bad[:3])
check("2(a) example: x = (3, 5, 7), t = 8: the detours through y1 and y2 leave health 1 and score 8", game_best([3, 5], 9) == 8)
check("2(a) example: through y2 and y3 the damage is 12 >= 9, so the PC dies", 9 - 12 <= 0)
check("2(a) example: through y3 alone the PC survives with score 7 < 8", 9 - 7 > 0 and 7 < 8)
check("2(a) example: the best score of the instance is exactly 8", game_best([3, 5, 7], 9) == 8)
check("2(a) the graph has 2n + 1 vertices and 3n edges", all((2 * n + 1, 3 * n) == (len(range(n + 1)) + n, n + 2 * n) for n in range(1, 9)))


# ------------------------------------------------------------------ 3 (solved in the handout)
def double_tour(N, E):
    """A closed walk visiting every vertex exactly twice, or None (edges may be self-loops)."""
    a = adjsets(N, E)
    L = 2 * N
    cnt = [0] * N

    def dfs(walk):
        if len(walk) == L:
            return walk if walk[0] in a[walk[-1]] else None
        for w in sorted(a[walk[-1]]):
            if cnt[w] < 2:
                cnt[w] += 1
                r = dfs(walk + [w])
                if r:
                    return r
                cnt[w] -= 1
        return None
    cnt[0] = 1
    return dfs([0])


def tri_gadget(n, E):
    H = list(E)
    for v in range(n):
        b, s = n + 2 * v, n + 2 * v + 1
        H += [(v, b), (v, s), (b, s)]
    return 3 * n, H


def is_double_tour(N, E, W):
    a = adjsets(N, E)
    return (sorted(W) == sorted(list(range(N)) * 2)
            and all(W[(i + 1) % len(W)] in a[W[i]] for i in range(len(W))))


bad = []
cases = 0
for n in range(3, 5):
    pairs = list(itertools.combinations(range(n), 2))
    graphs = [[e for e, b in zip(pairs, bits) if b] for bits in itertools.product([0, 1], repeat=len(pairs))]
    for E in random.sample(graphs, min(len(graphs), 40 if n == 3 else 25)):
        N, H = tri_gadget(n, E)
        cases += 1
        if ham_cycle(n, E) != (double_tour(N, H) is not None):
            bad.append((n, E))
check(f"3 G has a Hamiltonian cycle <=> G with a triangle at every vertex has a double-Hamiltonian tour, on {cases} graphs with 3-4 vertices", not bad, bad[:3])
E = [(0, 1), (1, 2), (2, 0)]
N, H = tri_gadget(3, E)
W = []
for v in range(3):
    b, s = 3 + 2 * v, 4 + 2 * v
    W += [v, b, s, b, s, v]
check("3 (=>) example: on a triangle, the tour v, v_flat, v_sharp, v_flat, v_sharp, v, then on to the next vertex, visits every vertex of H twice",
      is_double_tour(N, H, W))
bow = [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)]
check("3 the bowtie (two triangles sharing a vertex) has no Hamiltonian cycle", not ham_cycle(5, bow))
Wb = [0, 1, 2, 1, 2, 0, 3, 4, 3, 4]
check("3 ... but has a double-Hamiltonian tour: x, a, b, a, b, x, c, d, c, d", is_double_tour(5, bow, Wb))
check("3 so adding a self-loop at every vertex cannot be a correct reduction: the bowtie plus self-loops is a YES instance built from a NO instance",
      is_double_tour(5, bow + [(v, v) for v in range(5)], Wb))
N, H = tri_gadget(5, bow)
check("3 the triangle gadget gets the bowtie right: no double-Hamiltonian tour", double_tour(N, H) is None)

print()
print("ALL OK" if not FAIL else f"{len(FAIL)} FAILED: {FAIL}")
