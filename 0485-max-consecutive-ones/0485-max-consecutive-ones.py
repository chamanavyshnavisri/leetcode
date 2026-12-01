class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        n=len(nums)
        count=0
        maxi=0
        for i in nums:
            if i!=1:
                count=0
            else:
                count+=1
            maxi=max(maxi,count)
        return maxi
        