class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        def charfreq(string):
            chardict=dict()
            for i in string:
                if i in chardict.keys():
                    chardict[i] = chardict[i]+1
                else:
                    chardict[i] = 1
            return chardict
        if charfreq(s) == charfreq(t) and len(s) == len(t):
        # if set(s) == set(t) and len(s) == len(t):
            return True
        else:
            return False