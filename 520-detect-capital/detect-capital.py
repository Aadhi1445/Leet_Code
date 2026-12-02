class Solution:
    def detectCapitalUse(self, word: str) -> bool:

        if word.isupper():
            return True
        if word.islower():
            return True
        if word.istitle():
            return True
        return False
        # if word[0].isupper():
        #     for i in range(1,len(word)):
        #         if word[i].isupper():
        #             return False
        #     else:
        #         return True
        # else:
        #     return False
        