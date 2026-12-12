class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        # # method 1 -> TC : O(n * l) where l is length of shortest string
        # for i in range(len(strs[0])):
        #     for char in strs[1:]:
        #         if i >= len(char) or char[i] != strs[0][i]:
        #             return strs[0][:i]
        # return strs[0]
        # method 2
        strs.sort()
        a, b = strs[0], strs[-1]
        limit = min(len(a), len(b))
        for i in range(limit):
            if a[i] != b[i]:
                return a[:i]
        return a[:limit]