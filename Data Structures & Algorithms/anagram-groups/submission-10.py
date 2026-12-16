class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        charlistdict = defaultdict(list)
        for i in strs:
            charlist = [0] * 26
            for j in i:
                charlist[ord(j) - 97] += 1
            key = tuple(charlist)
            charlistdict[key].append(i)
        return list(charlistdict.values())