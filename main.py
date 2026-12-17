import os

BITIDX = {1 << i: i for i in range(64)}


def components(adj, mask):
    comps = []
    rest = mask
    while rest:
        s = rest & -rest
        comp = s
        frontier = s
        while frontier:
            nb = 0
            f = frontier
            while f:
                b = f & -f
                nb |= adj[BITIDX[b]]
                f ^= b
            frontier = nb & rest & ~comp
            comp |= frontier
        comps.append(comp)
        rest &= ~comp
    return comps


def bipartite_matching(adj, mask):
    """Matching size if the induced subgraph is bipartite, else None.

    By Koenig's theorem the matching size is then the vertex cover size.
    """
    color_a = 0
    color_b = 0
    rest = mask
    while rest:
        s = rest & -rest
        color_a |= s
        frontier = s
        rest &= ~s
        cur_a = True
        while frontier:
            nb = 0
            f = frontier
            while f:
                b = f & -f
                nb |= adj[BITIDX[b]]
                f ^= b
            nb &= mask
            if cur_a:
                if nb & color_a:
                    return None
                frontier = nb & rest
                color_b |= frontier
            else:
                if nb & color_b:
                    return None
                frontier = nb & rest
                color_a |= frontier
            rest &= ~frontier
            cur_a = not cur_a
    match_r = {}

    def aug(v, seen):
        nb = adj[v] & mask
        while nb:
            b = nb & -nb
            u = BITIDX[b]
            nb ^= b
            if u in seen:
                continue
            seen.add(u)
            if u not in match_r or aug(match_r[u], seen):
                match_r[u] = v
                return True
        return False

    size = 0
    left = color_a
    while left:
        b = left & -left
        if aug(BITIDX[b], set()):
            size += 1
        left ^= b
    return size


def max_independent(adj, mask):
    """Exact independence number via maximum-clique search on the complement.

    Candidates are bitmasks; a greedy colouring of the complement (colour
    classes are cliques of the original graph) gives the pruning bound.
    Order entries pack vertex and colour into one int: vertex | colour << 6.
    """
    cadj = [0] * 64
    m = mask
    while m:
        b = m & -m
        v = BITIDX[b]
        m ^= b
        cadj[v] = mask & ~adj[v] & ~b
    best = 0

    def color_sort(p):
        order = []
        append = order.append
        color = 0
        adj_local = adj
        bitidx = BITIDX
        while p:
            color += 1
            q = p
            cc = color << 6
            while q:
                b = q & -q
                v = bitidx[b]
                append(v | cc)
                p ^= b
                q &= adj_local[v]
        return order

    def expand(order, cand, size):
        nonlocal best
        cadj_local = cadj
        sort_local = color_sort
        for i in range(len(order) - 1, -1, -1):
            e = order[i]
            if size + (e >> 6) <= best:
                return
            v = e & 63
            cand ^= 1 << v
            newmask = cadj_local[v] & cand
            if newmask:
                expand(sort_local(newmask), newmask, size + 1)
            elif size + 1 > best:
                best = size + 1

    expand(color_sort(mask), mask, 0)
    return best


def cover_size(n, adj):
    mask = 0
    for v in range(n):
        if adj[v]:
            mask |= 1 << v
    alpha = n - mask.bit_count()
    if mask:
        for comp in components(adj, mask):
            mm = bipartite_matching(adj, comp)
            if mm is not None:
                alpha += comp.bit_count() - mm
            else:
                alpha += max_independent(adj, comp)
    return n - alpha


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    out = []
    i = 1
    for _ in range(nums[0]):
        n = nums[i]
        m = nums[i + 1]
        i += 2
        adj = [0] * n
        end = i + 2 * m
        while i < end:
            u = nums[i]
            v = nums[i + 1]
            i += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(cover_size(n, adj)))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for name in sorted(os.listdir(in_dir)):
        if name.endswith(".in"):
            with open(os.path.join(in_dir, name), "rb") as fh:
                data = fh.read()
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(solve(data))


if __name__ == "__main__":
    main()
