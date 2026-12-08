class Solution:
    def simplifyPath(self, path: str) -> str:
        i=0
        stack=[]
        s=path.split("/")
        while i<len(s):
            if s[i]=="":
                pass
            elif s[i]=="..":
                if stack!=[]:    
                    stack.pop()
                else:
                    pass    
            elif s[i]==".":
                pass
            elif s[i]!="":
                stack.append(s[i])
            i+=1
        return "/"+"/".join(stack)