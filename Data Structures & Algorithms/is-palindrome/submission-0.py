class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = " ".join(ch.lower() for ch in s if ch.isalnum())
        rev = clean[::-1]
        return rev == clean
        