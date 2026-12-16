class Solution:
    def isPalindrome(self, s: str) -> bool:
        # string = []
        # for c in s:
        #     if c == ' ' or not c.isalnum():
        #         continue
        #     else:
        #         string.append(c.lower())
        # final = ''.join(string)
        # return final == final[::-1]

        p1, p2 = 0, len(s) - 1
        while p1 < p2:
            if s[p1] == ' ' or not s[p1].isalnum():
                p1 += 1
            elif s[p2] == ' ' or not s[p2].isalnum():
                p2 -= 1
            elif s[p1].lower() != s[p2].lower():
                return False
            else:
                p1 += 1
                p2 -= 1
        return True
            