class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:

        if len(nums)==2:
            return nums

        l=[]
        for i in nums:
            if nums.count(i)==1:
                l.append(i)
        return l


        # d={}
        # l=[]
        # for i in nums:
        #     d[i]=d.get(i,0)+1
        # for i in d:
        #     if d[i]==1:
        #         l.append(i)
        # return l
