class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for word in strs:
            counter = frozenset(Counter(word).items())
            groups[counter].append(word)
        
        result = []
        for k,v in groups.items():
            result.append(v)

        return result