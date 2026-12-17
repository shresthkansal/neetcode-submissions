class Solution:

    def encode(self, strs: List[str]):
        string = ('||||').join(strs) if len(strs) != 0 else '<><><>'
        return string

    def decode(self, s) -> List:
        lis = s.split('||||') if (s) != '<><><>' else []
        return lis