class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        r = []
        w = []
        b = []


        for i in nums:
            if i == 0:
                r.append(0)
            
            if i == 1:
                w.append(1)

            if i == 2:
                b.append(2)

        nums[:] = r + w + b
        