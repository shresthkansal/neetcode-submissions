class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]: 
        def charDictMaker(string):
            chardict=dict()
            for i in string:
                if i in chardict.keys():
                    chardict[i] = chardict[i]+1
                else:
                    chardict[i] = 1
            
            key = frozenset(chardict.items())
            return key
        


        charDictDict = dict()
        for i in range(len(strs)):
            char = strs[i]
            key = charDictMaker(char)
            if key in charDictDict.keys():
                charDictDict[key].append(char)
            else: 
                charDictDict[key] = [char]
        
        return list(charDictDict.values())
            

