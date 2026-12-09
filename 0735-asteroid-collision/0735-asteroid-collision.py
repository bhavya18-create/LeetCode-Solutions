
class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack=[]
        i=0
        while i<len(asteroids):
            if asteroids[i]>0:
                stack.append(asteroids[i])
            else:
                p=asteroids[i]
                while stack and stack[-1]>0:
                    top=stack[-1]
                    if abs(p)>top:
                        stack.pop()
                    elif abs(p)==top:
                        stack.pop()
                        p=0
                        break
                    else:
                        p=0
                        break
                if p!=0:
                    stack.append(p)
            i+=1
        return stack
