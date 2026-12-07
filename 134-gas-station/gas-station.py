class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:

        tg = 0
        tc = 0
        si = 0
        cg = 0

        for i in range(len(gas)):

            tg += gas[i]
            tc += cost[i]

            cg += gas[i] - cost[i]

            if cg < 0:
                si = i + 1
                cg = 0

        if tg < tc:
            return -1

        return si
        