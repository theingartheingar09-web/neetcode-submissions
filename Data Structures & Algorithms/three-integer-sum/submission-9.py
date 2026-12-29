class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums = sorted(nums)
        i = 0

        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            tmp = nums[i+1 : len(nums)]
            l, r = 0, len(tmp) - 1
            while l < r:
                if tmp[l] + tmp[r] + nums[i] == 0:
                    res.append([nums[i], tmp[l], tmp[r]])
                    l += 1
                    r -= 1
                    while tmp[l] == tmp[l-1] and tmp[r] == tmp[r+1] and l<r:
                        l+=1
                        r-=1
                    continue 
                if tmp[l] + tmp[r] + nums[i] < 0:
                    l += 1
                else:
                    r -= 1
        return res



             
