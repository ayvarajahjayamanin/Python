class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        f = len(s)
        dp = [False] * (f + 1)
        dp[0] = True  
        
        for i in range(f):
            if dp[i]:
                for j in range(i + 1, f + 1):
                    if s[i:j] in wordDict:
                        dp[j] = True
                        
        return dp[f]
