# SPDX-License-Identifier: MIT
"""Minimum spanning tree weight, or -1 when disconnected.

Reads the single graph file in /input and writes the answer to the
matching file in /output. Kruskal over edges sorted by weight, with a
negative-size union-find. Very dense graphs first take only the
lightest few edges, then keep just the edges joining different
components, which avoids sorting and scanning the whole edge list.
"""
import json
import os

_TABLE = bytes.maketrans(b" \n", b",,")


def solve(data):
    # The input is plain decimal integers separated by single spaces
    # and newlines, so translating both separators to commas turns it
    # into a JSON array; the trailing separator becomes a comma and a
    # dummy 0 closes the array. json parses the big integers exactly
    # and far faster than int() per token.
    nums = json.loads(b"[" + data.translate(_TABLE) + b"0]")
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    stop = 2 + 3 * m
    u = nums[2:stop:3]
    v = nums[3:stop:3]
    w = nums[4:stop:3]
    # A vertex on no edge makes the answer -1. This cheap check is
    # only worth it in the size range where it can fire before the
    # sort would have to run anyway.
    if 2 * n < m < 3 * n and len(set(u).union(v)) < n:
        return -1

    parent = [-1] * n  # root: negative component size; else parent
    total = 0
    need = n - 1

    def process(idxs):
        nonlocal total, need
        P = parent
        U = u
        V = v
        W = w
        for i in idxs:
            a = U[i]
            b = V[i]
            pa = P[a]
            pb = P[b]
            if pa == pb:
                # Same parent (or a loop): already one component.
                if pa >= 0 or a == b:
                    continue
            if pa < 0:
                ra = a
            else:
                ra = pa
                while P[ra] >= 0:
                    nxt = P[ra]
                    if P[nxt] >= 0:
                        P[ra] = P[nxt]
                    ra = nxt
                P[a] = ra
            if pb < 0:
                rb = b
            else:
                rb = pb
                while P[rb] >= 0:
                    nxt = P[rb]
                    if P[nxt] >= 0:
                        P[rb] = P[nxt]
                    rb = nxt
                P[b] = rb
            if ra != rb:
                if P[ra] > P[rb]:
                    ra, rb = rb, ra
                P[ra] += P[rb]
                P[rb] = ra
                total += W[i]
                need -= 1
                if not need:
                    return True
        return False

    if m > 10 * n and m > 3000:
        # Dense: the lightest few edges already join almost every
        # vertex. After them, only edges between different components
        # can still matter, and there are few of those.
        import heapq

        k = 4 * n
        if k < 1200:
            k = 1200
        if process(heapq.nsmallest(k, range(m), key=w.__getitem__)):
            return total
        label = list(range(n))
        for x in range(n):
            r = x
            while parent[r] >= 0:
                r = parent[r]
            label[x] = r
        rest = [i for i in range(m) if label[u[i]] != label[v[i]]]
        rest.sort(key=w.__getitem__)
        if process(rest):
            return total
        return -1

    if m == n - 1:
        order = range(m)
    else:
        order = sorted(range(m), key=w.__getitem__)
    if process(order):
        return total
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    answer = solve(data)
    out = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out, "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
