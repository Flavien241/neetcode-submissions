class Solution:
    def isPalindrome(self, s: str) -> bool:
        interdit = ["?",".", ]
        s=s.replace(" ","")
        s = "".join(c for c in s if c.isalnum()).lower()     
        print(s)
        milieu = len(s)//2
        print(milieu)
        j=len(s)-1
        i=0
        while i<len(s):
            if (s[i] != s[j]):
                return False
            i+=1
            j-=1
        return True




            

        
        