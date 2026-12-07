class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

            for i in range(len(matrix)):



                if matrix[i][0] <= target and matrix[i][-1] >= target:
                    temp = matrix[i]


                    l , r = 0 , len(temp) - 1


                    while l <= r:
                        mid = (r + l) // 2

                        if temp[mid] > target:
                            r = mid - 1

                        elif temp[mid] < target:
                            l = mid + 1 

                        elif temp[mid] == target:
                            return True

            return False                   

                


        
        