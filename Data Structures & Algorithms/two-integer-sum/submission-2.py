class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        Pairs: dict[int, int] = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in Pairs:
                return[Pairs.get(diff), i]
            Pairs[num] = i