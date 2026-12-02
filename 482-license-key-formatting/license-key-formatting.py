class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        l = []
        count = 0
        for i in range(len(s)-1, -1, -1):
            if s[i] == '-':
                continue
            l.append(s[i].upper())
            count += 1
            if count == k:
                l.append('-')
                count = 0
        if l and l[-1] == '-':
            l.pop()
        l.reverse()
        return "".join(l)
        # l=[]
        # k1=k
        # for i in range(len(s)-1,-1,-1):
        #     if k==0:
        #         l.append('-')
        #         k=k1
        #     if 'a'<=s[i]<='z' or ('A'<=s[i]<='Z') or ('0'<=s[i]<='9'):
        #         if 'a'<=s[i]<='z':
        #             n=ord(s[i])
        #             i=chr(n-32)
        #             l.append(i)
        #         else:
        #             l.append(s[i])
        #         k=k-1
        # l.reverse()
        # for i in range(len(l)-1,-1,-1):
        #     if l[i]=='-':
        #         l.remove(i)

        # return "".join(l)
            
            










































































