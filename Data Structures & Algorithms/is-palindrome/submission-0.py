class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) < 2:
            return True

        new_s = self.clean_string(s)
        i = 0
        j = len(new_s)-1
        while i < j:
            if new_s[i] != new_s[j]:
                return False
            i += 1
            j -= 1
        
        return True


    def clean_string(self, s: str) -> str:
        new_s = ""

        for c in s:
            if (ord(c) >= ord('a') and ord(c) <= ord('z')) or (ord(c) >= ord('A') and ord(c) <= ord('Z')) or (ord(c) >= ord('0') and ord(c) <= ord('9')):
                new_s += c.lower()

        return new_s