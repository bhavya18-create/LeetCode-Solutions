class Solution:
    def convertToBase7(self, num: int) -> str:
        p=str(num)
        res=""
        if p[0]=="-":
            nums=0-int(p)
        elif p=="0":
            return p    
        else:
            nums=int(p)    
        while nums>0:
            x=nums%7
            res=str(x)+res
            nums=nums//7
        if p[0]=="-":
            return "-"+res
        else:
            return res        