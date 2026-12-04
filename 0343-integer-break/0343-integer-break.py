class Solution:
    def integerBreak(self,n:int)->int:
        if n==2:
            return 1
        if n==3:
            return 2
        x=n//3
        p=n%3
        if p==0:
            return 3**x
        elif p==1:
            return (3**(x-1))*4
        else:
            return (3**x)*2