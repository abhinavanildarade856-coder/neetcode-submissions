class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        res = float("inf")

        def poss(x):
            sub , curcap = 1 , x

            for i in nums:

                if curcap - i < 0:
                    curcap = x
                    sub +=1
                
                curcap -= i

            return sub <= k

        l , r = max(nums) , sum(nums)

        while (l <= r):

            x = (l+r) // 2

            if poss(x):
                res = min(res ,x)
                r = x - 1

            else:
                l = x + 1

        return res

        