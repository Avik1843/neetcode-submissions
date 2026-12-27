class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        pat_win={}
        sli_win={}
        st=0
        if len(s1)>len(s2):
            return False
        for i in s1:
            pat_win[i]=1+pat_win.get(i,0)
        for end in range(len(s1)):
            sli_win[s2[end]]=1+sli_win.get(s2[end],0)
        if pat_win==sli_win:
            return True
        else:
            for end in range(len(s1),len(s2)):
                sli_win[s2[end]]=1+sli_win.get(s2[end],0)
                sli_win[s2[st]] -= 1
                if sli_win[s2[st]] == 0:
                    sli_win.pop(s2[st])
                st+=1
                if sli_win==pat_win:
                    return True
        return False



        