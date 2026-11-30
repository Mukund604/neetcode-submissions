class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = []
        hashMap = {}
        res = []

        for num in nums:
            if num in hashMap:
                hashMap[num] += 1
            else:
                hashMap[num] = 1
        
        for value, freq in hashMap.items():
            heapq.heappush(heap, (-freq, value))
        
        while k > 0:
            res.append(heapq.heappop(heap)[1])
            k -= 1
        return res
