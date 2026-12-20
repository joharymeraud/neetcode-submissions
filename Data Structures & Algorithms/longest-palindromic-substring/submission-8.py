class Solution:
    def longestPalindrome(self, s: str) -> str:
        r=0
        c=0
        sCopy = "%" + "%".join(s) + "%"
        def longestPal(centre):
            i=0
            while centre-i>=0 and centre+i <=len(sCopy)-1 and sCopy[centre+i]==sCopy[centre-i]:
                i+=1
            return i-1,centre
        for centre in range(len(sCopy)):
            taille,centre=longestPal(centre)
            if taille>r:
                r,c=taille,centre
        start = (c - r) // 2
        return s[start : start + r]

