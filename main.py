import os
from heapq import heapify, heappop, heappush


def solve(data, pos, out):
    n = int(data[pos])
    m = int(data[pos + 1])
    s = int(data[pos + 2])
    pos += 3

    hubs = [int(x) for x in data[pos:pos + s]]
    pos += s

    deg = [0] * n
    eu = []
    ev = []
    ew = []
    tokens = iter(data[pos:pos + 3 * m])
    for u, v, w in zip(tokens, tokens, tokens):
        u = int(u)
        eu.append(u)
        ev.append(int(v))
        ew.append(int(w))
        deg[u] += 1
    pos += 3 * m

    start = [0] * (n + 1)
    acc = 0
    for i in range(n):
        start[i] = acc
        acc += deg[i]
    start[n] = acc

    fill = start[:]
    to = [0] * m
    wt = [0] * m
    for u, v, w in zip(eu, ev, ew):
        j = fill[u]
        to[j] = v
        wt[j] = w
        fill[u] = j + 1

    dist = [-1] * n
    heap = []
    for h in hubs:
        if dist[h] != 0:
            dist[h] = 0
            heap.append((0, h))
    heapify(heap)

    count = 0
    total = 0
    push = heappush
    pop = heappop
    while heap:
        d, u = pop(heap)
        if d > dist[u]:
            continue
        count += 1
        total += d
        for j in range(start[u], start[u + 1]):
            v = to[j]
            dv = dist[v]
            nd = d + wt[j]
            if dv < 0 or nd < dv:
                dist[v] = nd
                push(heap, (nd, v))
    out.append('%d %d' % (count, total))
    return pos


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read().split()
    t = int(data[0])
    pos = 1
    out = []
    for _ in range(t):
        pos = solve(data, pos, out)
    target = '/output/' + (name[:-3] if name.endswith('.in') else name) + '.out'
    with open(target, 'w') as f:
        f.write('\n'.join(out) + '\n')


main()
