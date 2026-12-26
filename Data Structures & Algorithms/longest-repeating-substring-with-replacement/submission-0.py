class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count={}
        res=0
        st=0
        for end in range(len(s)):
            count[s[end]]=1+count.get(s[end],0)
            while (end-st+1)-max(count.values())>k:
                count[s[st]]-=1
                st+=1
            res=max(res,end-st+1)
        return res