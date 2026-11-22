class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) < 2:
            return [strs]

        result = {}
        for string in strs:
            count = [0] * 26
            for char in string:
                count[ord(char) - ord('a')] += 1

            if tuple(count) not in result:
                result[tuple(count)] = [string]
            else:
                result[tuple(count)].append(string)

        return result.values()
        

