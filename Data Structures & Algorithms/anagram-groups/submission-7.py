class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        charlistdict = dict()
        for i in strs:
            charlist = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
            for j in i:
                charlist[ord(j)-97]+=1 
            key = tuple(charlist)
            charlistdict.setdefault(key, []).append(i)
        return list(charlistdict.values())