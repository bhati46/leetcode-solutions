class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        n=len(obstacleGrid)
        m=len(obstacleGrid[0])
        if n==1 and m==1 and obstacleGrid[0][0]:
            return 0
        dp=[[-1]*m for _ in range(n)]
        def fun(i,j):
            if i<0 or j<0:
                return 0
            if obstacleGrid[i][j]==1:
                return 0
            if i==0 and j==0:
                return 1
            if dp[i][j]!=-1:
                return dp[i][j]
            up=fun(i-1,j)
            left=fun(i,j-1)
            dp[i][j]=up+left
            return dp[i][j]
        return fun(n-1,m-1)