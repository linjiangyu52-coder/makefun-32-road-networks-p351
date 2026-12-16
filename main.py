import os
from _heapq import heappop, heappush


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    out = []
    append = out.append
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        seg = nums[pos:pos + 3 * m]
        pos += 3 * m
        it = iter(seg)
        maxw = 0
        for u, v, w in zip(it, it, it):
            adj[u].append((v << 20) | w)
            if w > maxw:
                maxw = w
        inf = 1 << 62
        dist = [inf] * n
        count = 0
        total = 0
        if maxw <= 48 and m > 4 * n:
            # Dial's algorithm: frontier distances span at most maxw,
            # so a circular bucket ring of maxw + 1 lists suffices.
            ring = maxw + 1
            buckets = [[] for _ in range(ring)]
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    buckets[0].append(h)
            d = 0
            live = len(hubs)
            while live:
                bucket = buckets[d % ring]
                while bucket:
                    u = bucket.pop()
                    if dist[u] != d:
                        continue
                    live -= 1
                    count += 1
                    total += d
                    for e in adj[u]:
                        v = e >> 20
                        nd = d + (e & 1048575)
                        if nd < dist[v]:
                            if dist[v] == inf:
                                live += 1
                            dist[v] = nd
                            buckets[nd % ring].append(v)
                d += 1
        else:
            heap = []
            push = heappush
            pop = heappop
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    heap.append(h)
            while heap:
                packed = pop(heap)
                d = packed >> 13
                u = packed & 8191
                if d != dist[u]:
                    continue
                count += 1
                total += d
                base = d << 13
                for e in adj[u]:
                    v = e >> 20
                    nd = d + (e & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, base + ((e & 1048575) << 13) + v)
        append(str(count) + " " + str(total))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        for name in names:
            with open(os.path.join(in_dir, name), "rb") as fh:
                result = solve(fh.read())
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(result)
    else:
        import sys
        sys.stdout.write(solve(sys.stdin.buffer.read()))


main()
