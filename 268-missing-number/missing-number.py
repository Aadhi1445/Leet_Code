class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        k=len(nums)
        current_total=sum(nums)
        total=k*(k+1)//2
        return total-current_total
        # k=0
        # for i in range(len(nums)+1):
        #     if k not in nums:
        #         return k
        #     k+=1
        






        