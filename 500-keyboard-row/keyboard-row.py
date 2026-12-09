class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        def check(x):
            x=x.lower()
            x=set(x)
            row1 = set("qwertyuiop")
            row2 = set("asdfghjkl")
            row3 = set("zxcvbnm")
            r1=r2=r3=0
            for i in x:
                if i in row1:
                    r1+=1
                elif i in row2:
                    r2+=1
                else:
                    r3+=1
            if r1==len(x) or r2==len(x) or r3==len(x):
                return True
            else:
                return False
        l=[]
        for i in words:
            if check(i):
                # i=i.lower()
                l.append(i)
        return l




        # row1 = set("qwertyuiop")
        # row2 = set("asdfghjkl")
        # row3 = set("zxcvbnm")

        # l = []

        # for i in words:
        #     x = set(i.lower())

        #     if x.issubset(row1) or x.issubset(row2) or x.issubset(row3):
        #         l.append(i)

        # return l

            
        
        