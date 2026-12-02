class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split(" ")

        res = []

        for word in words:
            res.append(word[::-1])

        return " ".join(res)
        # l=s.split()
        # for i in range(len(l)):
        #     e=''
        #     for j in range(len(l[i])-1,-1,-1):
        #         e+=l[i][j]
        #     l[i]=e
        # return " ".join(l)
            



        