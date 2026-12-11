import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    n, m = nums[0], nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    # Pack each edge into one int: weight in the high bits, then u, then v
    # (u, v < 50000 < 2**16, weight < 2**62). Sorting packed ints is much
    # faster than sorting tuples, and weight order is preserved exactly.
    it = iter(nums[2:])
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        ru = parent[u]
        if ru != u:
            while parent[ru] != ru:
                ru = parent[ru]
            while parent[u] != ru:
                parent[u], u = ru, parent[u]
        rv = parent[v]
        if rv != v:
            while parent[rv] != rv:
                rv = parent[rv]
            while parent[v] != rv:
                parent[v], v = rv, parent[v]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if in_dir and out_dir:
        name = os.listdir(in_dir)[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        out_path = os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out")
    elif os.path.isdir("/input") and os.listdir("/input"):
        name = os.listdir("/input")[0]
        with open(os.path.join("/input", name), "rb") as f:
            data = f.read()
        out_path = os.path.join("/output", name.rsplit(".", 1)[0] + ".out")
    else:
        with open(sys.argv[1], "rb") as f:
            data = f.read()
        out_path = sys.argv[2]
    ans = solve(data)
    with open(out_path, "w") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
