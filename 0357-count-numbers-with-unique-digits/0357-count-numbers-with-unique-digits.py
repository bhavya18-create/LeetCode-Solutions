class Solution:
    def countNumbersWithUniqueDigits(self,n:int)->int:
        if n==1:
            return 10
        if n==0:
            return 1
        sum1=10
        def function(n):
            p=1
            for i in range(0,n):
                if i<2:
                    p=p*9
                else:
                    p=p*(9-i+1)
            return p
        ans=sum1
        for i in range(2,n+1):
            ans=ans+function(i)
        return ans