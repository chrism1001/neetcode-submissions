class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if len(temperatures) <= 1:
            return [0]

        result = [0]*len(temperatures)
        for i in range(len(temperatures)):
            day = temperatures[i]
            current_warmest = day
            for j in range(i+1, len(temperatures)):
                if temperatures[j] > current_warmest:
                    current_warmest = max(temperatures[j], current_warmest)
                    result[i] = j - i
                    break
        return result
