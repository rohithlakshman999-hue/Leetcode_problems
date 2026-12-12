class Solution(object):
    def twoSum(self, numbers, target):
        l=0
        r=len(numbers)-1
        while l<r:
            s=numbers[l]+numbers[r]
            if s==target:
                return [numbers[l+1],numbers[r+1]]
            elif s<target:
                l+=1
            else:
                r-=1
        return []
