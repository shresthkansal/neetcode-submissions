class Solution:

    def encode(self, strs: List[str]):
        string = ('||||').join(strs) if len(strs) != 0 else 'ldsajldjkasdkklasjdskldkasl'
        return string

    def decode(self, s) -> List:
        lis = s.split('||||') if (s) != 'ldsajldjkasdkklasjdskldkasl' else []
        return lis