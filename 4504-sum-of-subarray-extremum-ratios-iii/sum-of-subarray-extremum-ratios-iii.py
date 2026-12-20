class Solution(object):
    def extremumRatioSum(self, nums):
        n=len(nums)
        i=0
        count=0
        while i<n:
            j=i
            while j<n and nums[j]==nums[i]:
                j+=1
            length=j-i
            count+=(length*(length+1))//2
            i=j
        return count
            