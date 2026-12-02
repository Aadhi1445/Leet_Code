class Solution:
    def toHex(self, num: int) -> str:

        if num == 0:
            return "0"

        num = num & 0xffffffff

        hexa = "0123456789abcdef"
        res = ""

        while num:
            rem = num % 16
            res = hexa[rem] + res
            num //= 16

        return res
        