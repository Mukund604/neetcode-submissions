from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = []
        res = []
        prevSet = Counter(nums)
        for num, freq in prevSet.items():
            heapq.heappush(heap, (-freq, num))
        while k > 0:
            res.append(heapq.heappop(heap)[1])
            k -= 1
        return res
