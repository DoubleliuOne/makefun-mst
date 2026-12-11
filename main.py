import sys, os

def read_input():
    try:
        names = os.listdir('/input')
        if names:
            with open('/input/' + names[0], 'rb') as f:
                return f.read(), names[0]
    except OSError:
        pass
    return sys.stdin.buffer.read(), None

def write_output(text, name):
    if name:
        try:
            os.makedirs('/output', exist_ok=True)
            base = name[:-3] if name.endswith('.in') else name
            with open('/output/' + base + '.out', 'w') as f:
                f.write(text)
            return
        except OSError:
            pass
    sys.stdout.write(text)

def main():
    raw, name = read_input()
    data = list(map(int, raw.split()))
    if not data:
        return
    n, m = data[0], data[1]
    if n == 1:
        write_output("0\n", name); return
    edges = []
    idx = 2
    for _ in range(m):
        u, v, w = data[idx], data[idx+1], data[idx+2]; idx += 3
        if u != v:
            edges.append((w, u, v))
    edges.sort()
    # Union by size with inlined path-halving find: fewer calls in the hot loop.
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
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
    write_output((str(total) if taken == n - 1 else "-1") + "\n", name)

if __name__ == "__main__":
    main()
