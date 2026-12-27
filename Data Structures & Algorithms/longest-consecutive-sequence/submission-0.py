class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)
        nums = set(nums)
        table = {}
        for num in nums:
            if num-1 not in nums:
                table[num] = 1
        for num in table:
            nextno = num + 1
            while True:
                if nextno in nums:
                    table[num] += 1
                    nextno += 1
                else:
                    break
        return max(table.values())
            



