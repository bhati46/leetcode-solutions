class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        d=dict()
        d[nums[0]]=1
        for i in range(1,len(nums)):
            if nums[i] not in  d:
                d[nums[i]]=1
            else:
                d[nums[i]]+=1
        print(d)
        for i,j in d.items():
            if j==1:
                return i