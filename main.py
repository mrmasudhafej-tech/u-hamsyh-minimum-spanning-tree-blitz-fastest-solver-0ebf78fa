import os
import sys


def solve(nums):
    n = nums[0]
    if n == 1:
        return 0
    # Fewer edges than n - 1 can never connect n vertices: skip the sort.
    if nums[1] < n - 1:
        return -1
    # Triples in the input are (u, v, w); zip them as (w, u, v) so that
    # sorting orders edges by weight, the order Kruskal's algorithm needs.
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    # Inline find with path halving (no per-edge function calls): the
    # timed loop's hot path, kept in locals for speed.
    for w, u, v in edges:
        if u == v:
            continue
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        answer = solve(list(map(int, data.split())))
        os.makedirs("/output", exist_ok=True)
        stem = name[:-3] if name.endswith(".in") else name
        with open("/output/" + stem + ".out", "wb") as f:
            f.write(str(answer).encode() + b"\n")
    else:
        # Fallback for local runs without an /input mount: read stdin,
        # write the answer to stdout. Grading always uses /input.
        answer = solve(list(map(int, sys.stdin.buffer.read().split())))
        sys.stdout.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
