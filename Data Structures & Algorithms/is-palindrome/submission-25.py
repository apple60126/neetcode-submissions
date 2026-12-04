class Solution:
    def isPalindrome(self, s: str) -> bool:
        ch_s = "".join(ch.lower() for ch in s if ch.isalnum())
        
        l = 0
        r = len(ch_s) - 1

        while l <= r:
            if ch_s[l] == ch_s[r]:
                l += 1
                r -= 1

            else: return False
        return True
