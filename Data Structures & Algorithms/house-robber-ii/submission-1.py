class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]

        memo1 = [-1] * len(nums[1:])
        memo2 = [-1] * len(nums[:-1])

        return max(
            self.dfs(0, nums[1:], memo1),
            self.dfs(0, nums[:-1], memo2)
        )

    def dfs(self, i, nums, memo):

        if i >= len(nums):
            return 0

        if memo[i] != -1:
            return memo[i]

        memo[i] = max(
            
            self.dfs(i + 1, nums, memo),

            nums[i] + self.dfs(i + 2, nums, memo)
        )

        return memo[i]