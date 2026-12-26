class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        st,end=0,0
        uni=set()
        maxi=0
        for end in range(len(s)):
            while s[end] in uni:
                uni.remove(s[st])
                st+=1
            uni.add(s[end])
            maxi=max(maxi,end-st+1)
        return maxi