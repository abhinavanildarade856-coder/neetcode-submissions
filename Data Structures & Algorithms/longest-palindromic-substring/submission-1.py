
class Solution:
    def longestPalindrome(self, s: str) -> str:

        res = []

        def expand(l, r):
            nonlocal res

            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1

            res.append(s[l+1:r])
            return 

        for i in range(len(s)):

            odd = expand(i, i)
            even = expand(i, i + 1)

        return max(res  , key= len)
