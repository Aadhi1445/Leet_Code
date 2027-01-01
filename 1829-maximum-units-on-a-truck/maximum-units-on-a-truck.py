class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key = lambda x:x[1],reverse=True)        
        units=0
        index=0
        count=0
        while count<truckSize and index<len(boxTypes):
            if count+boxTypes[index][0]<=truckSize:
                units+=boxTypes[index][0]*boxTypes[index][1]
                count+=boxTypes[index][0]
            else:
                remaining=truckSize-count
                units+=remaining*boxTypes[index][1]
                count=truckSize
            index+=1
        return units
                
