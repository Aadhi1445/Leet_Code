class Solution:
    def countPrimes(self, n: int) -> int:

        if n <= 2:
            return 0

        prime = [True] * n

        prime[0] = False
        prime[1] = False

        for i in range(2, int(n ** 0.5) + 1):

            if prime[i]:

                for j in range(i * i, n, i):
                    prime[j] = False

        return sum(prime)

        # def fun(x):
        #     if x==2 or x==3:
        #         return True
        #     for i in range(2,int(x**0.5)+1):
        #         if x%i==0:
        #             return False
        #     else:
        #         return True
        # c=0
        # if n==0 or n==1 or n==2:
        #     return 0
        # if n==3:
        #     return 1
        # for i in range(2,n):
        #     if i%2==0:
        #         continue
        #     else:
        #         if fun(i):
        #             c+=1
                
        return c

            
        