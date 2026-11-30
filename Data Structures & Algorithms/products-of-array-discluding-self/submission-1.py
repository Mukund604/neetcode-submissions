class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        leftArr, rightArr = [1] * n, [1] * n
        left, right = 1, 1

        for i in range(n):
            j = -i -1
            leftArr[i] = left
            rightArr[j] = right
            left *= nums[i]
            right *= nums[j]
        return [l * r for l, r in zip(leftArr, rightArr)]
