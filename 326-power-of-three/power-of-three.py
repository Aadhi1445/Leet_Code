class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n <= 0:
            return False

        while n % 3 == 0:
            n //= 3

        return n == 1
        # if n<=0:
        #     return False
        # if n==1:
        #     return True
        # # if n>1:
        # for i in range(1,n+1):
        #     if 3**i==(n) or ():
        #         return True
        #     if 3**i >n:
        #         return False
        # # else:
        # #     for i in range()
        # #     if (-3**i)==(n):
        # #         return True
        # #     if (-3**i) < -n:
        # #         return False
            

        