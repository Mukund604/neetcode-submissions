class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevSet = {}

        for index, num in enumerate(nums):
            diff = target - num
            if diff in prevSet:
                return [prevSet[diff],index]
            prevSet[num] = index
        return -1