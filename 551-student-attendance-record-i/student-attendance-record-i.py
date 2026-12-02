class Solution:
    def checkRecord(self, s: str) -> bool:
        # count1=0
        count2=0
        for i in range(len(s)):
            if s[i]=='A':
                count2+=1
                if count2>=2:
                    return False
            if s[i]=='L' and i<=(len(s)-3):
                if s[i+1]=='L' and s[i+2]=='L':
                    return False
        else:
            return True
        