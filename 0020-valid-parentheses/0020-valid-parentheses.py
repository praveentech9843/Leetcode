class Solution:
    def isValid(self, s: str) -> bool:
        falg=True
        stack=[]
        for i in s:
            if i in "({[":
                stack.append(i)
            else:
                if not stack:
                    return False
                n=stack.pop()
                if i==")" and n!="(":
                    return False
                if i=="}" and n!="{":
                    return False
                if i=="]" and n!="[":
                    return False
        return len(stack)==0