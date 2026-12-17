# from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = defaultdict(int)
        for i in nums:
            map[i]+=1
        l = (list(map.values()))
        l.sort()
        target = set(l[-k:])
        res = []
        for i in map:
            if map[i] in target:
                res.append(i)
    
        return res