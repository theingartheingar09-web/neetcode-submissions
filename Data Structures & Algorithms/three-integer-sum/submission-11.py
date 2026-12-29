class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums = sorted(nums)
        i = 0

        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            l, r = i+1, len(nums) - 1
            while l < r:
                if nums[l] + nums[r] + nums[i] == 0:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l-1] and nums[r] == nums[r+1] and l<r:
                        l+=1
                        r-=1
                    continue 
                if nums[l] + nums[r] + nums[i] < 0:
                    l += 1
                else:
                    r -= 1
        return res



             
