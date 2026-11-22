class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l, r = 0, len(matrix)-1
        while l < r:
            mid = l + ((r-l) // 2)
            if matrix[mid][-1] < target:
                l = mid + 1
            elif matrix[mid][0] > target:
                r = mid - 1
            else:
                break 

        li = matrix[l + ((r-l) // 2)]
        print(li)
        l, r = 0, len(li)-1
        while l < r:
            mid = l + ((r-l) // 2)
            if li[mid] >= target:
                r = mid
            else:
                l = mid + 1
        
        return True if li[l] == target else False