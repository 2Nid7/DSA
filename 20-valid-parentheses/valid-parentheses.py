class Solution:
    def isValid(self, s: str) -> bool:
        n=len(s)
        if len(s)==0:
            return True
        stack=[]
        i=0
        while i<n:
            if s[i]==')' and  stack:
                if stack[-1]=='(':
                    stack.pop()
                else:
                    return False
            elif s[i]=='}' and  stack:
                if stack[-1]=='{':
                    stack.pop()
                else:
                    return False
            elif s[i]==']' and  stack:
                if stack[-1]=='[':
                    stack.pop()
                else:
                    return False
            else:
                stack.append(s[i])
            i+=1
        return len(stack)==0

        