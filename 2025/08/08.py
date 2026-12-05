import math
from collections import defaultdict

points = [[int(x) for x in line.strip().split(",")] for line in open("sample.txt")]

n = len(points)

# 1. Generate all pairs with their distance
edges = []
for i in range(n):
    for j in range(i + 1, n):
        d = math.dist(points[i], points[j])
        edges.append((d, i, j))

# 2. Sort by distance (shortest first)
edges.sort()
parent=list(range(n))
size=[1]*n

print(size)

def find(x):
    if parent[x]!=x:
        parent[x]=find(parent[x])
    return parent[x]

def union(x,y):
    rx,ry=find(x),find(y)
    if rx==ry:
        return False
    parent[rx]=ry
    size[rx]+=size[ry]
    return True

k=10
for dist,i,j in edges[:k]:
    union(i,j)

components = defaultdict(int)
for i in range(n):
    components[find(i)] += 1

sizes = sorted(components.values(), reverse=True)
print(sizes)
print(sizes[0] * sizes[1] * sizes[2])

