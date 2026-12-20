class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        s=0
        temp=x
        while x>0:
            s+=x%10
            x=x//10
        if temp%s==0:
            return s
        return -1

        