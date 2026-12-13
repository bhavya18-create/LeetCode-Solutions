class Solution:
    def replaceDigits(self, s: str) -> str:
        stack=[]
        i=0
        while i<len(s):
            if s[i] in "1234567890":
                a=ord(stack[-1])
                b=int(s[i])
                p=a+b
                stack.append(chr(p))
            else:
                stack.append(s[i])
            i+=1
        return "".join(stack)            