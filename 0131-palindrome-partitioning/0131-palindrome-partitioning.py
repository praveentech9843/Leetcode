class Solution:
    def partition(self, s: str) -> list[list[str]]:
        ans=[]
        def solve(start,a):
            if start==len(s):
                ans.append(a)
                return
            for i in range(start,len(s)):
                word=s[start:i+1]
                if word==word[::-1]:
                    solve(i+1,a+[word])
        solve(0,[])
        return ans
