class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        f = Counter(nums)
        ans = []
        for key,val in f.items():
            heapq.heappush(ans, (val, key))
            if len(ans)>k:
                heapq.heappop(ans)
        res = []
        while ans:
            res.append(heapq.heappop(ans)[1])
        return res

        