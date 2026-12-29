class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums = sorted(nums)
        for i in range (len(nums)-2):
            tmp = nums[i+1 : len(nums)]
            l, r = 0, len(tmp) - 1
            while l < r:
                if tmp[l] + tmp[r] + nums[i] == 0:
                    if [nums[i], tmp[l], tmp[r]] not in res:
                        res.append([nums[i], tmp[l], tmp[r]])
                    l += 1
                    r -= 1
                    continue 
                if tmp[l] + tmp[r] + nums[i] < 0:
                    l += 1
                else:
                    r -= 1
        return res



             
