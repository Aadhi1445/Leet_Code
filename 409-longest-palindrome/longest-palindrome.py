class Solution:
    def longestPalindrome(self, s: str) -> int:

        d = {}

        for i in s:
            d[i] = d.get(i, 0) + 1

        total_count = 0

        for i in d.values():
            total_count += (i // 2) * 2

        if total_count < len(s):
            total_count += 1

        return total_count
        # d={}
        # for i in s:
        #     d[i]=d.get(i,0)+1
        # total_count=0
        # odd_count =0
        # for i in d.values():
        #     if i%2==0:
        #         total_count+=i
        #     else:
        #         if i%2!=0:
        #             odd_count+=1
        #             total_count+=(i-1)
        # if odd_count>0:
        #     total_count+=1
        # return total_count