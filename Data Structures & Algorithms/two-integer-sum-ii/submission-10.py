class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        nums = numbers

        l  , r = 0 , len(nums) - 1

        while l < r:

            x = nums[l]  + nums[r]

            if target == x:
                return [ l+1 , r+1]

            elif x < target: 
                l +=1

            elif x > target:
                r -= 1 
