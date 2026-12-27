class Solution:
    def canJump(self, nums: list[int]) -> bool:
        reach=0
        for i in range(len(nums)):
            if i>reach:
                return False
            reach=max(reach,i+nums[i])
        return True
        # k=0
        # index=0
        # # 3 0 0 4
        # for i in range(len(nums)):
        #     if  (i!=len(nums)-1) and nums[i]==0  :
        #         return False
        # else:
        #     return True
        