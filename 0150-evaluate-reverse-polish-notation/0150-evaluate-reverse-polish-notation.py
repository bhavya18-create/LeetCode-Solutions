class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack=[]
        i=0
        while i<len(tokens):
            if tokens[i] not in "+-*/":
                stack.append(int(tokens[i]))
            else:
                o=tokens[i]
                n2=int(stack.pop())
                n1=int(stack.pop())
                if o=="+":
                    stack.append(n1+n2)
                if o=="-":
                    stack.append(n1-n2)
                if o=="*":
                    stack.append(n1*n2)
                if o=="/":
                    stack.append(int(n1/n2))
            i+=1
        return stack[-1]                            