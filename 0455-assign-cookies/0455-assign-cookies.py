class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        g1=len(g)
        s1=len(s)
        i=0
        j=0
        ans=0
        while i<g1 and j<s1:
            if g[i]<=s[j]:
                ans+=1
                i+=1
                j+=1
            else:
                j+=1
        return ans

        