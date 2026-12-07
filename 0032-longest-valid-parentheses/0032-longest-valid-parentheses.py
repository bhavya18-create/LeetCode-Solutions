class Solution:
    def longestValidParentheses(self, s: str) -> int:
        top=-1
        stack=[]
        i=0
        p=0
        stack.append(-1)
        while i<len(s):
            if s[i]=="(":
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    a=stack[-1]
                    p=max(p,i-a)     
            i+=1        
        return p             