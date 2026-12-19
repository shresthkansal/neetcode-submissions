class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        nums_l = sorted(tuple(set(nums)))
        max_c,c = 1,1
        for i in range(1,len(nums_l)):
            if nums_l[i-1] == nums_l[i]-1:
                c+=1
            else:
                c=1
            max_c = (c if c>max_c else max_c)

        return max_c

