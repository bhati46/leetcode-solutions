class Solution:
    def countDigits(self, num: int) -> int:
        c=0
        x=num
        while x>0:
            a=x%10
            if num%a==0:
                c+=1
            x//=10
        return c
