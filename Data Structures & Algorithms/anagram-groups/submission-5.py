class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        myMap = defaultdict(list)
        for ch in strs:
            arr = [0] * 26
            for c in ch:
                arr[ord("a") - ord(c)] += 1
            myMap[tuple(arr)].append(ch)

        res = []
        for key, val in myMap.items():
            res.append(val)

        return res
            