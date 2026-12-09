class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        res=0
        for i in nums:
            res^=i 
        return res
        # we are doing xor for each element it will remove duplicate 
        # if we xor any 2 same number then it would be 0 and if xor 0 with any no. then it would give
        # the same no.