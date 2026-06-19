class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        a=map(str,digits)
        d=int("".join(a))
        b=str(d+1)
        c=list(map(int, b))
        return c