class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        #print(graph)

        count = 0
        visited = set()

        def dfs(node, parent):
            if node in visited:
                return
            #print('visiting', node)
            visited.add(node)

            for e in graph[node]:
                #print('parent', node, 'node', e)
                dfs(e, node)
                
        for i in range(n):
            if i not in visited:
                count += 1
                dfs(i, -1)
            #print(count, i, visited)
        
        return count

