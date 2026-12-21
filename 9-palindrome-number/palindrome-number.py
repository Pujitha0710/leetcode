class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        if x == 0:
            return True
        # t = x
        # ans = 0
        # i = 1
        # while t > 0:
        #     b = t % 10
        #     print(i,"Step :", t)
        #     ans = ans * 10 + b
        #     print(i,"Step :",ans)
        #     t = t // 10
        #     print(i,"Step :",t)
        #     i += 1
        # return ans == x
        s = str(x)
        return s[:] == s[::-1]
        