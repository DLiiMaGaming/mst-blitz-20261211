"""Minimum spanning tree weight, exact, as fast as plain Python allows.

Reads the single graph in /input/<id>.in and writes the MST total weight
(or -1 when disconnected) to /output/<id>.out.

Design choices, each measured against the alternatives on synthetic
graphs shaped like the disclosed tests (dense, repeated small weights,
long chain, star, disconnected, loops/repeated edges, zeros/giants):

* Parsing dominates, so large inputs are parsed by the C scanner behind
  json.loads: the input format is plain decimal integers separated by
  single spaces and LFs, so translating both separators to commas and
  wrapping in brackets yields a JSON array of exactly the input's
  integers, arbitrary precision included.  That measured about twice as
  fast as map(int, data.split()).  Small inputs keep the split path so
  they do not pay the json import.
* Edges are ordered by sorting indices with the weight list's own
  __getitem__ as key.  That beat sorting (weight, u, v) tuples, packed
  single-integer keys, padded byte-string weights, and permuting the
  endpoint lists into sorted order.
* Kruskal with iterative union-find (path halving, union by size),
  skipping loops and stopping as soon as n - 1 edges are taken.
* When the graph holds between two and three edges per vertex, a cheap
  distinct-endpoint count first checks for an isolated vertex, which
  settles disconnectedness without sorting; the check costs far less
  than the sort it can save and is skipped outside that band.
* A graph with fewer than n - 1 edges, or a single vertex, is answered
  from the header alone.  With exactly n - 1 edges no sort is needed:
  the edges either form the tree or they do not connect the graph.
"""

import os

# Maps the two separator bytes (space, LF) to commas for the JSON parse.
_SEPARATORS = bytes.maketrans(b" \n", b",,")


def solve(data):
    """Return the MST total weight of the graph in `data`, or -1."""
    head, _, _ = data.partition(b"\n")
    first, _, second = head.partition(b" ")
    n = int(first)
    if n == 1:
        return 0
    m = int(second)
    if m < n - 1:
        return -1

    if len(data) > 65536:
        from json import loads

        body = data[:-1] if data.endswith(b"\n") else data.rstrip()
        a = loads(b"[" + body.translate(_SEPARATORS) + b"]")
    else:
        a = list(map(int, data.split()))

    u = a[2::3]
    v = a[3::3]
    w = a[4::3]

    if 2 * n < m < 3 * n and len(set(u + v)) < n:
        return -1  # some vertex is on no edge at all

    if m == n - 1:
        order = range(m)
    else:
        order = sorted(range(m), key=w.__getitem__)

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    # Local aliases: the scan below is the hot loop on every large test,
    # so it touches nothing but locals and the three edge lists.  The
    # weight of an edge is read only when the edge actually joins the
    # tree, never for the far more numerous rejected edges.
    par = parent
    siz = size
    us = u
    vs = v
    ws = w
    for i in order:
        uu = us[i]
        vv = vs[i]
        if uu == vv:
            continue  # a loop never joins the tree
        ru = uu
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = vv
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru != rv:
            if siz[ru] < siz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            siz[ru] += siz[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    answer = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
