
class Solution:
    def decodeString(self, s: str) -> str:
        stack=[]
        i=0
        while i<len(s):
            if s[i]!="]":
                stack.append(s[i])
            if s[i]=="]":
                l=""
                while stack[-1]!="[":
                    l=stack.pop()+l
                stack.pop()
                digit=""
                while stack and stack[-1].isdigit():
                    digit=stack.pop()+digit
                
                stack.append(int(digit)*l)
            i+=1
        return "".join(stack)
