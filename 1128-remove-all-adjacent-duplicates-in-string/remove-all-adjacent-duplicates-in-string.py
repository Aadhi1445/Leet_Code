class Solution:
    def removeDuplicates(self, s: str) -> str:
        l=[]
        for i in s:
            if len(l)==0:
                l.append(i)
            else:
                t=l[-1]
                if i==t:
                    k=l.pop()
                else:
                    l.append(i)
        return ''.join(l)



        