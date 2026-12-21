class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        rich=0
        for i in accounts:
            sum=0
            for j in i:
                sum+=j
            if sum>rich:
                rich=sum
        return rich
        
        