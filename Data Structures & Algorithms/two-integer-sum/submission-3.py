class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        chart = {}
        for i, num in enumerate(nums):
            if target-num in chart:
                return [chart.get(target-num), i]
            chart[num] = i