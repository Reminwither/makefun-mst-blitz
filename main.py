import os

name = os.listdir('/input')[0]
data = open('/input/' + name, 'rb').read()
tokens = data.split()
n = int(tokens[0])
m = int(tokens[1])
need = n - 1

parent = list(range(n))
size = [1] * n

answer = 0
taken = 0

if need == 0:
    answer = 0
elif m < need:
    answer = -1
elif m > 8 * n:
    # Dense: sort raw weight byte-tokens bucketed by digit-length.
    # Kruskal stops after n-1 unions, so most weights are never parsed.
    buckets = [[] for _ in range(20)]
    for w, u, v in zip(tokens[4::3], tokens[2::3], tokens[3::3]):
        buckets[len(w)].append((w, u, v))

    for bucket in buckets:
        if not bucket:
            continue
        bucket.sort()  # same digit-length => byte order == numeric order
        for w, u, v in bucket:
            x = int(u)
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            y = int(v)
            while parent[y] != y:
                parent[y] = parent[parent[y]]
                y = parent[y]
            if x != y:
                if size[x] < size[y]:
                    x, y = y, x
                parent[y] = x
                size[x] += size[y]
                answer += int(w)
                taken += 1
                if taken == need:
                    break
        if taken == need:
            break

    if taken < need:
        answer = -1
else:
    # Sparse: parse everything with C-level map(int, ...); most edges are used.
    nums = list(map(int, tokens))
    edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))

    for w, u, v in edges:
        x = u
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        y = v
        while parent[y] != y:
            parent[y] = parent[parent[y]]
            y = parent[y]
        if x != y:
            if size[x] < size[y]:
                x, y = y, x
            parent[y] = x
            size[x] += size[y]
            answer += w
            taken += 1
            if taken == need:
                break

    if taken < need:
        answer = -1

open('/output/' + name[:-3] + '.out', 'w').write(str(answer) + '\n')
