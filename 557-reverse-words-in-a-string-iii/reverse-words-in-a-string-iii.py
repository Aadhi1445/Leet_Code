class Solution:
    def reverseWords(self, s: str) -> str:
        l=s.split()
        for i in range(len(l)):
            e=''
            for j in range(len(l[i])-1,-1,-1):
                e+=l[i][j]
            l[i]=e
        return " ".join(l)
            



        