class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        for i in range(len(strs[0])):
            for char in strs[1:]:
                if i >= len(char) or char[i] != strs[0][i]:
                    return strs[0][:i]
        return strs[0]