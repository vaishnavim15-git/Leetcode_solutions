class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        d={}
        rank=1
        s=sorted(arr)
        for i in range(len(s)):
            if s[i] not in d:
                d[s[i]]=rank
                rank+=1
        res=[]
        for i in range(len(arr)):
            res.append(d[arr[i]])
        return res
solution=Solution()