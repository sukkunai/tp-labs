import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    n = int(input_data[0])
    m = int(input_data[1])

    adj = [[] for _ in range(n)]

    idx = 2
    for _ in range(m):
        u = int(input_data[idx]) - 1 
        v = int(input_data[idx+1]) - 1
        idx += 2
        
        adj[u].append(v)
        adj[v].append(u)
        
    visited = [False] * n
    component = []

    stack = [0] 
    visited[0] = True
    
    while stack:
        v = stack.pop()
        component.append(v) 
        
        for neighbor in adj[v]:
            if not visited[neighbor]:
                visited[neighbor] = True
                stack.append(neighbor)

    component.sort()

    print(len(component))
    print(*(v + 1 for v in component))

if __name__ == '__main__':
    solve()