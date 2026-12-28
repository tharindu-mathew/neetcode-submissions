class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        visited = set()

        graph = [[] for _ in range(n)]

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
            
        #print(edges, edges[0])

        def has_cycles(node, parent):
            if node in visited:
                return True

            visited.add(node)
            for e in graph[node]:
                if e == parent:
                    continue
                if has_cycles(e, node):
                    return True
                
            return False
        
        return (not has_cycles(0, -1)) and len(visited) == n

