class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        # "I speak Goat Latin"
        l=sentence.split()
        s={'a','e','i','o','u','A','E','I','O','U'}
        for i in range(len(l)):
            k=l[i][0]
            if k in s:
                l[i]=l[i]+'ma'+((i+1)*'a')
            else:
                l[i]=l[i][1:len(l[i])]+k+'ma'+((i+1)*'a')
        return ' '.join(l)