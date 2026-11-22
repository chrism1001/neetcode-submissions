class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) < 2:
            return [strs]

        m = {}
        for string in strs:
            key = self.get_key(string)
            if key not in m:
                m[key] = [string]
            else:
                m[key].append(string)

        result = []
        for key, val in m.items():
            result.append(val)
        return result


    def get_key(self, string) -> str:
        m = {}
        new_key = ""

        for c in sorted(string):
            if c not in m:
                m[c] = 1
            else:
                m[c] += 1

        for key, val in m.items():
            new_key += f"{key}#{val}"

        return new_key
        

