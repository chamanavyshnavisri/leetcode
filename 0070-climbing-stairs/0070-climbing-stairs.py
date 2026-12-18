class Solution:
    def steps(self,n,dp):
            if n==1:
                return 1
            if n==2:
                return 2
            if dp[n]!=-1:
                return dp[n]
            n1=self.steps(n-1,dp)
            n2=self.steps(n-2,dp)
            dp[n]=n1+n2
            return dp[n]
    def climbStairs(self, n: int) -> int:
        dp=[-1]*(n+1)
        return self.steps(n,dp)
        

        