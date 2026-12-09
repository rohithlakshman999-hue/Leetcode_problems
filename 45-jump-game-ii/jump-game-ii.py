class Solution(object):
    def jump(self, nums):
        far=0
        n=len(nums)
        cur=0
        jump=0
        for i in range(n-1):
            far=max(far,i+nums[i])
            if i ==cur:
                jump=jump+1
                cur=far
        return jump
