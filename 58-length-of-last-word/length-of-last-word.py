class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        b=s.split()
        c=len(b)
        return len(b[c-1])
        