class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        myMap = defaultdict(int)
        for num in nums:
            myMap[num] += 1
        
        arr = []

        for key, val in myMap.items():
            heapq.heappush(arr, [-val,key])

        res = []

        for i in range(k):
            res.append(heapq.heappop(arr)[1])

        return res

        