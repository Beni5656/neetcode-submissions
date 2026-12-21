class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 0 or n == 1:
            return 1
        elif n == 2:
            return 2

        dp = []
        dp.append(1)
        dp.append(1)
        dp.append(2)

        for i in range(3, n + 1):
            dp.append(dp[i - 1] + dp[i - 2])

        return dp[-1]