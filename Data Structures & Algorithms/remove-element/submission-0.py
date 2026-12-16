class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:

        
        
        res = []

        for p in nums:

            if p != val:
                res.append(p)

        
        nums[:] = res

        return len(res)