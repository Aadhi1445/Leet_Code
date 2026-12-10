class Solution:
    def finalString(self, s: str) -> str:
        rs=''
        for j in s:
            if j!='i':
                rs+=j
            else:
                rs=rs[::-1]
        return rs

        