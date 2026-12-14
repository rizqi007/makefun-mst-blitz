import sys


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if len(data) < 2:
        print(-1)
        return

    n, m = data[0], data[1]
    if n == 1:
        print(0)
        return
    if n <= 0 or m < n - 1:
        print(-1)
        return

    # Ignore anything beyond the declared edges, if present.
    expected = 2 + 3 * m
    if len(data) > expected:
        del data[expected:]

    # Edges arrive as (u, v, w); reorder to (w, u, v) for sorting.
    # Slicing and zip run in C and are much faster than a Python parse loop.
    edges = list(zip(data[4::3], data[2::3], data[3::3]))
    del data
    edges.sort()

    parent = list(range(n))
    size = [1] * n

    total = 0
    taken = 0
    need = n - 1

    for w, u, v in edges:
        # Find roots with path halving.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]

        if ru == rv:
            continue

        # Union by size.
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]

        total += w
        taken += 1
        if taken == need:
            print(total)
            return

    print(-1)


if __name__ == "__main__":
    solve()
