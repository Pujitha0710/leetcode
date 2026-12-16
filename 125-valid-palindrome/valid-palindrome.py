class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = []
        for c in s:
            if c == ' ' or not c.isalnum():
                continue
            else:
                string.append(c.lower())
        final = ''.join(string)
        return final == final[::-1]