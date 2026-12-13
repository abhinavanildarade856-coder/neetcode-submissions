class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        alp = {
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }
    

        res = []


        def fn(i , curstr):
            if len(curstr) == len(digits):
                res.append(curstr)
                return 

            for c in alp[digits[i]]:
                fn(i + 1 , curstr + c )

        if digits:
            fn(0 , "")

        return res        




        


        