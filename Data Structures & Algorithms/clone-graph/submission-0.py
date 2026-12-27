"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        visited = {}

        def dfs(node: Optional['Node']) -> Optional['Node']:
            if (not node):
                return None

            if node.val in visited:
                return visited[node.val]

            nn = Node(node.val)
            visited[node.val] = nn
            
            if node.neighbors:
                for nb in node.neighbors:
                    if not nn.neighbors:
                        nn.neighbors = []
                    nn.neighbors.append(dfs(nb))
            
            return nn

        return dfs(node)
            
        