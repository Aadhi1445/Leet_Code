class Solution:
    def reverse(self, x: int) -> int:

        sign = -1 if x < 0 else 1
        x = abs(x)

        nx = 0

        while x > 0:

            r = x % 10

            if nx > 214748364 or (nx == 214748364 and r > (7 if sign == 1 else 8)):
                return 0

            nx = nx * 10 + r

            x //= 10

        return nx * sign

        

        return nx
        # g=False
        # if x<0:
        #     g=True
        #     x=abs(x)
        # nx=0
        # while x > 0:
        #     r=x%10
        #     nx=nx*10+r
        #     x=x//10
        # if g:
        #     nx=-1*nx
        # return nx

            
        

        