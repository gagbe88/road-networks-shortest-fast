import os
from heapq import heappush, heappop


def solve(data, pos, out):
    n = int(data[pos])
    m = int(data[pos + 1])
    s = int(data[pos + 2])
    pos += 3

    hubs = [int(x) for x in data[pos:pos + s]]
    pos += s

    deg = [0] * n
    eu = [0] * m
    ev = [0] * m
    ew = [0] * m
    for i in range(m):
        u = int(data[pos])
        v = int(data[pos + 1])
        w = int(data[pos + 2])
        pos += 3
        eu[i] = u
        ev[i] = v
        ew[i] = w
        deg[u] += 1

    start = [0] * (n + 1)
    acc = 0
    for i in range(n):
        start[i] = acc
        acc += deg[i]
    start[n] = acc

    fill = start[:]
    to = [0] * m
    wt = [0] * m
    for i in range(m):
        u = eu[i]
        j = fill[u]
        to[j] = ev[i]
        wt[j] = ew[i]
        fill[u] = j + 1

    dist = [-1] * n
    heap = []
    for h in hubs:
        if dist[h] != 0:
            dist[h] = 0
            heap.append((0, h))
    from heapq import heapify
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
        a = start[u]
        b = start[u + 1]
        for j in range(a, b):
            nd = d + wt[j]
            v = to[j]
            if dist[v] < 0 or nd < dist[v]:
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
        f.write('\n'.join(out))
        f.write('\n')


main()
