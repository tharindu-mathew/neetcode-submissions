class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class Solution:
    def makeTrie(self, root:TrieNode, words: List[str]) -> Optional[TrieNode]:
        for word in words:
            node = root
            for c in word:
                if c not in node.children:
                    node.children[c] = TrieNode()
                #print(node.children)
                node = node.children[c]
            node.end = True

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        if len(board) == 0:
            return []
        
        rows = len(board)
        cols = len(board[0])

        self.root = TrieNode()
        self.makeTrie(self.root, words)

        res = set()
        curr = []

        def backtrack(node, r, c):
            if node.end:
                res.add("".join(curr))
                #return
            
            if not (0 <= r < rows and 0 <= c < cols):
                return

            ch = board[r][c]
            if ch in node.children:
                #print(ch, r, c, curr)
                curr.append(ch)
                board[r][c] = "#"
                backtrack(node.children[ch], r+1, c)
                backtrack(node.children[ch], r-1, c)
                backtrack(node.children[ch], r, c+1)
                backtrack(node.children[ch], r, c-1)
                board[r][c] = ch
                curr.pop()
        
        for r in range(rows):
            for c in range(cols):
                backtrack(self.root, r, c)
        
        return list(res)
