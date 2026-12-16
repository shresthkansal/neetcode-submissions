class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        charlistdict = dict()
        for i in strs:
            charlist = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
            for j in i:
                charlist[ord(j)-ord('a')]+=1 
            key = tuple(charlist)
            if key in charlistdict:
                charlistdict[key].append(i)
            else:
                charlistdict[key] = [i]
        return list(charlistdict.values())