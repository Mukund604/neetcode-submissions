class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left,right = 1, 1
        leftArr, rightArr = [0] * n, [0] * n

        for i in range(n):
            j = -i - 1
            leftArr[i] = left
            rightArr[j] = right
            right *= nums[j]
            left *= nums[i]
        
        return [l * r for l, r in zip(leftArr, rightArr)]