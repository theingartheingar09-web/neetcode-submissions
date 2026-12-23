class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        number_count = defaultdict(lambda: 0)
        for num in nums:
            number_count[num] += 1
        descending = list(sorted(number_count.items(), key = lambda item: item[1], reverse = True))
        answer = []
        for i in range(k):
            answer.append(descending[i][0])
        return answer


        