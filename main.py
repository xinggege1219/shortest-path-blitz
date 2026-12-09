import os
from heapq import heappop, heappush


def solve() -> None:
    in_dir = "/input"
    names = os.listdir(in_dir)
    if not names:
        return
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = list(map(int, f.read().split()))
    if not data:
        out_name = name.rsplit(".", 1)[0] + ".out"
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", out_name), "w") as f:
            f.write("")
        return

    n, m, q = data[0], data[1], data[2]
    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = data[idx]
        v = data[idx + 1]
        w = data[idx + 2]
        idx += 3
        if u != v:
            adj[u].append((v, w))

    by_source = {}
    for qi in range(q):
        s = data[idx]
        t = data[idx + 1]
        idx += 2
        if s in by_source:
            by_source[s].append((t, qi))
        else:
            by_source[s] = [(t, qi)]

    answers = [-1] * q
    inf = 1 << 62
    dist = [inf] * n
    seen = [0] * n
    stamp = 0

    for s, targets in by_source.items():
        pending = {}
        for t, qi in targets:
            if t == s:
                answers[qi] = 0
            elif t in pending:
                pending[t].append(qi)
            else:
                pending[t] = [qi]
        if not pending:
            continue

        stamp += 1
        dist[s] = 0
        seen[s] = stamp
        heap = [(0, s)]
        remaining = len(pending)
        push = heappush
        pop = heappop
        while heap and remaining:
            d, u = pop(heap)
            if seen[u] != stamp or d != dist[u]:
                continue
            hit = pending.pop(u, None)
            if hit is not None:
                for qi in hit:
                    answers[qi] = d
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != stamp or nd < dist[v]:
                    seen[v] = stamp
                    dist[v] = nd
                    push(heap, (nd, v))

    out_name = name.rsplit(".", 1)[0] + ".out"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_name), "w") as f:
        f.write("\n".join(map(str, answers)))
        if answers:
            f.write("\n")


if __name__ == "__main__":
    solve()
