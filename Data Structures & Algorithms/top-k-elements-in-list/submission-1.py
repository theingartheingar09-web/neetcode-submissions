class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        sort = [[] for i in range(len(nums)+1)]
        for num in count:
            sort[count.get(num)].append(num)
        res = []
        for i in range(len(nums), 0, -1):
            res.extend(sort[i])
            if len(res) == k:
                return res

            
        