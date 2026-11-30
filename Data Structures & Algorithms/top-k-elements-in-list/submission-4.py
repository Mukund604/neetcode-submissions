class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = []
        hashMap = {}

        for index, value in enumerate(nums):
            if value in hashMap:
                hashMap[value] += 1
            else:
                hashMap[value] = 1
            
        for value, freq in hashMap.items():
            heapq.heappush(heap, (-freq, value))
        
        res = []
        while k > 0:
            res.append(heapq.heappop(heap)[1])
            k -= 1
        
        return res