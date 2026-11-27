"""Exact checks for fixed and robust group lotteries; Python standard library only."""
from collections import deque
from fractions import Fraction as F
from itertools import product


def distances(graph, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)
    return dist


def check_paper_tree(k):
    # Figure 8: center u1, with k voter--candidate two-edge branches.
    graph = {i: [] for i in range(1, 2*k + 2)}
    def edge(a, b):
        graph[a].append(b)
        graph[b].append(a)
    for i in range(1, k + 1):
        edge(1, 2*i)
        edge(2*i, 2*i + 1)
    voter_distances = [distances(graph, 2*i) for i in range(1, k + 1)]
    for i, d in enumerate(voter_distances, start=1):
        assert len(d) == 2*k + 1 and d[1] == 1
        assert all(d[2*j + 1] == (1 if i == j else 3)
                   for j in range(1, k + 1))
    center = sum(F(d[1], k) for d in voter_distances)
    costs = [sum(F(d[2*j + 1], k) for d in voter_distances)
             for j in range(1, k + 1)]
    assert center == 1 and all(x == 3 - F(2, k) for x in costs)


def line_ratio(sizes, h, outlier_group, epsilon):
    """Raw distances and choices for a strict-preference two-candidate line.

    Place one voter at 1, all others at 0; candidates at 0 and 2-epsilon.
    Co-located voters are labels on the same metric point. Strictly distinct
    positions can be reached by an arbitrarily small perturbation.
    """
    k = len(sizes)
    groups = [[F(1) if g == outlier_group and i == 0 else F(0)
               for i in range(n)] for g, n in enumerate(sizes)]
    candidates = (F(0), 2 - epsilon)
    costs = [sum(sum(abs(v-c) for v in voters) / len(voters)
                 for voters in groups) / k for c in candidates]
    assert costs[0] > 0 and costs[0] < costs[1]
    expected = F(0)
    for chance, voters in zip(h, groups):
        for v in voters:
            ds = [abs(v-c) for c in candidates]
            assert ds[0] != ds[1]
            expected += chance * costs[ds.index(min(ds))] / len(voters)
    return expected / min(costs)


def fixed_bound(sizes, h):
    k = len(sizes)
    return 1 + 2*max(h[g]*(k-F(1, n)) for g, n in enumerate(sizes))


def lottery(scenarios):
    k = len(scenarios[0])
    if k == 1:
        return (F(1),)
    maxima = [max(s[g] for s in scenarios) for g in range(k)]
    inverse = [1/(k-F(1, n)) for n in maxima]
    normalizer = sum(inverse)
    return tuple(x/normalizer for x in inverse)


def grid_raw(scenarios, steps, epsilon):
    """Grid objective directly from line distances, not the bound formula."""
    best = None
    for i in range(steps+1):
        h = (F(i, steps), F(steps-i, steps))
        value = max(line_ratio(s, h, g, epsilon)
                    for s in scenarios for g in range(2))
        if best is None or value < best[0]:
            best = value, h
    return best


def main():
    for k in range(2, 13):
        check_paper_tree(k)
    print('Figure 8/Table 6: 11 trees, k=2..12; BFS distances and costs exact.')

    samples = [((1, 3), (F(1,2), F(1,2))),
               ((1, 3), (F(5,8), F(3,8))),
               ((2, 2), (F(1,2), F(1,2))),
               ((1, 2, 4), (F(1,3),)*3)]
    epsilons = [F(1,10), F(1,100), F(1,1000), F(1,100000)]
    for sizes, h in samples:
        bound = fixed_bound(sizes, h)
        for eps in epsilons:
            actual = max(line_ratio(sizes, h, g, eps) for g in range(len(sizes)))
            # The strict line instance is linear in epsilon and approaches the bound.
            assert actual < bound and bound-actual <= eps*len(sizes)*max(h)
        if len(set(h)) == 1:
            k = len(sizes)
            assert bound == 3 - F(2, k*max(sizes))
    assert fixed_bound(*samples[0]) == F(8,3)
    assert fixed_bound(*samples[1]) == F(9,4)
    print('Known sizes (1, 3): uniform group draw = 8/3, size-aware draw = 9/4.')
    print('Fixed-size line checks: 4 lotteries at 4 positive epsilons.')

    examples = [(((1,3),(3,1)), (F(1,2), F(1,2)), F(8,3)),
                (((1,5),(4,1)), (F(36,71), F(35,71)), F(197,71))]
    epsilon, steps = F(1,10000), 1000
    for scenarios, expected, expected_bound in examples:
        h = lottery(scenarios)
        assert h == expected
        grid = grid_raw(scenarios, steps, epsilon)
        # At positive epsilon, each raw line ratio has slope
        # 2*(k - 1/n_g) - k*epsilon in that group's probability.
        # Removing epsilon changes any lottery's value by at most k*epsilon.
        # Rounding a two-group lottery to the grid changes it by at most 2*k/steps.
        k = len(h)
        robust = max(fixed_bound(s, h) for s in scenarios)
        assert robust == expected_bound
        assert robust - k*epsilon <= grid[0] <= robust + F(2*k, steps)
        print('scenarios', scenarios, 'lottery', h, 'bound', robust,
              'grid h', grid[1], 'grid strict ratio', float(grid[0]))
    print('Raw grid checks: 2 scenario sets x 1001 lotteries x 2 vectors x 2 outliers = 8008.')
    assert lottery(((1,),)) == (F(1),) and fixed_bound((1,), (F(1),)) == 1

    # Fixed total n, fixed k: f(x)=x/(kx-1) is strictly convex for k>1.
    tested = 0
    for k in range(2, 5):
        for total in range(k, 13):
            parts = [p for p in product(range(1, total+1), repeat=k) if sum(p) == total]
            def optimal(p):
                a = [k-F(1,n) for n in p]
                return 1+2/sum(1/x for x in a)
            vals = [(optimal(p), p) for p in parts]
            best = max(v for v,p in vals)
            for value, partition in vals:
                assert (value == best) == (max(partition)-min(partition) <= 1)
                ceiling = 3 - F(2, total)
                assert value <= ceiling
                assert (value == ceiling) == (min(partition) == max(partition))
            tested += len(parts)
    print('Balanced-partition and 3-2/n checks:', tested, 'ordered partitions, k=2..4, n<=12.')


if __name__ == '__main__':
    main()
