class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        for i in s:
            if i not in "abcdefghijklmnopqrstuvwxyz0123456789":
                s = s.replace(i, "")
        new_s = s[::-1]
        return s==new_s
        