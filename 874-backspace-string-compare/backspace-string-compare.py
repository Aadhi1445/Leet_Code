class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        l1=[]
        l2=[]
        for i in s:
            if i!='#':
                l1.append(i)
            elif l1:
                l1.pop()
        for j in t:
            if j!='#':
                l2.append(j)
            elif l2:
                l2.pop()
        return l1==l2
        
        # return ''.join(l1)==''.join(l2)

        