class Solution(object):
    def subsets(self, nums):
        result=[]
        def array(ind,path):
            if ind==len(nums):
                result.append(list(path))
                return 
            path.append(nums[ind])
            array(ind+1,path)
            path.pop()
            array(ind+1,path)
        array(0,[])
        return result
    