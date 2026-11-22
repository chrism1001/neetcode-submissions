class Solution:
    def countBits(self, n: int) -> List[int]:
        result = [0]*(n+1)

        for i in range(n+1):
            num = i
            print(num)
            while num > 0:
                if num & 1:
                    result[i] += 1
                num >>= 1

        return result