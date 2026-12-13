from collections import defaultdict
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
        
        
        # seen = {}
        # for char in strs:
        #     key = tuple(sorted(char))        
        #     if key in seen:
        #         seen[key].append(char)
        #     else:
        #         seen[key] = [char]
        # return list(seen.values())

        groups = defaultdict(list)
        for s in strs:
            groups[''.join(sorted(s))].append(s)
        return list(groups.values())