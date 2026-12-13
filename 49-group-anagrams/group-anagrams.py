class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # ans = []
        # seen = set()
        # for i, a in enumerate(strs):
        #     grp = []
        #     key = tuple(sorted(a))
        #     if key in seen:
        #         continue
        #     grp.append(a)
        #     seen.add(key)
        #     for j, b in enumerate(strs):
        #         if i != j:
        #             if key == tuple(sorted(b)):
        #                 grp.append(b)
        #     ans.append(grp)
        # return ans
        
        ans = []
        seen = {}
        for char in strs:
            key = tuple(sorted(char))        
            if key in seen:
                seen[key].append(char)
            else:
                seen[key] = [char]
        for value in seen.values():
            ans.append(list(value))
        return ans