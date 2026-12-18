class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        n_zeros = 0
        prod=1 if n != 0 else 0
        for i in range(n):
            j = nums[i]
            if j == 0:
                n_zeros +=1
                index=i
            else:
                prod *= j

        output = [0]*n
        if n_zeros == 1:
            output[index] = prod
        elif n_zeros > 1:
            pass
        else:
            for i in range(len(output)):
                output[i] = int(prod/nums[i]) if nums[i] != 0 else prod
        return output