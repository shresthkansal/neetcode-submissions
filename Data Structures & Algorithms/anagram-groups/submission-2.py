class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        charlistdict = dict()
        for i in strs:
            charlist = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
            for j in i:
                charlist[ord(j)-ord('a')]+=1 
            if tuple(charlist) in charlistdict:
                charlistdict[tuple(charlist)].append(i)
            else:
                charlistdict[tuple(charlist)] = [i]
        return list(charlistdict.values())