class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for i in strs:
            count = [0] * 26
            for j in i:
                count[ord(j)-97] += 1
            key = tuple(count)
            group = groups.get(key, [])
            group.append(i)
            groups[key] = group
        answer = []
        for key in groups:
            answer.append(groups.get(key))
        return answer

        