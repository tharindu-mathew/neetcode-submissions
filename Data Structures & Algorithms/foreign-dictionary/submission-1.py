class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        graph = {c:set() for word in words for c in word }

        for w1, w2 in zip(words, words[1:]):
            min_len = min(len(w1), len(w2))
            if len(w1) > len(w2) and w2[:min_len] == w1[:min_len]:
                return ""
            for i in range(min_len):
                if w1[i] != w2[i]:
                    graph[w1[i]].add(w2[i])
                    break

        visited = set()
        done = set()

        res = []

        def dfs(node):
            if node in visited:
                return True
            if node in done:
                return False
            
            visited.add(node)
            for e in graph[node]:
                if dfs(e):
                    return True

            visited.remove(node)
            done.add(node)

            res.append(node)
            return False

        
        for node in graph:
            if node not in done and dfs(node):
                return ""
        res.reverse()
        return "".join(res)
            

        
        


                    
            