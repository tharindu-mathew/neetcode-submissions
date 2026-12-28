class Node:
    def __init__(self, id: int):
        self.id = id
        self.edges = []

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        graph = [-1] * numCourses

        for i in range(numCourses):
            graph[i] = Node(i)

        for edge in prerequisites:
            cls, pre = edge[0], edge[1]
            graph[pre].edges.append(cls)

        def dfs(node, visted):
            if node.id in done:
                #checked before, no cycle
                return False
                
            if node.id in visited:
                    # cycle
                    #print(node.id)
                    return True

            visited.add(node.id)
            for e in node.edges:
                #print(node.id)
                if dfs(graph[e], visited):
                    return True
            done.add(node.id)
            visited.remove(node.id)

            return False

        done = set()
        visited = set()
        for node in graph:
            if (dfs(node, visited)):
                return False
        
        return True

        