class Solution:
    def addBinary(self, a: str, b: str) -> str:
        def decimal(s):
            sum=0
            c=0
            for i in range(len(s)-1,-1,-1):
                i=int(s[i])
                sum+=i*(2**c)
                c+=1
            return sum
        def binary(s):
            if s==0:
                return '0'
            l=[]
            while s>0:
                r=s%2
                l.append(str(r))
                s=s//2
            l.reverse()
            return "".join(l)
        k=decimal(a)+decimal(b)
        return binary(k)  

        