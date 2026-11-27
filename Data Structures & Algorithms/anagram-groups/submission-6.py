class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        myMap = defaultdict(list)

        for ch in strs:
            myMap["".join(sorted(ch))].append(ch)
        
        res = []
        for key, val in myMap.items():
            res.append(val)

        return res
        