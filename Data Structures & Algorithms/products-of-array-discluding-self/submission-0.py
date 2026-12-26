class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        tmp = 1
        prefix = [0] * len(nums)
        for i in range(len(nums)-1, 0, -1):
            prefix[i] = tmp
            tmp *= nums[i]
        prefix[0] = tmp
        tmp = 1
        suffix = [0] * len(nums)
        for i in range(len(nums)-1):
            suffix[i] = tmp
            tmp *= nums[i]
        suffix[len(nums) - 1] = tmp
        res = [0] * len(nums)
        for i in range(len(nums)):
            res[i] = suffix[i] * prefix[i]
        return res
