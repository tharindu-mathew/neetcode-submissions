class TrieNode():
    def __init__(self):
        self.children = {}
        self.end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.end = True

    def search(self, word: str) -> bool:
        return self.backtrack_search(word, 0, self.root)
            
    def backtrack_search(self, search, i, node):
        if i == len(search):
            #print(node.end, node.children, search)
            return node.end

        for k in node.children:
            if search[i] == "." or search[i] == k:
                if self.backtrack_search(search, i+1, node.children[k]):
                    return True

        return False

