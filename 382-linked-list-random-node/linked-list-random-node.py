# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):

    def __init__(self, head):
        self.head=head
        

    def getRandom(self):
        ans=0
        count=0
        cur=self.head
        while cur is not None:
            count+=1
            if random.randint(1,count)==1:
                ans=cur.val
            cur=cur.next
        return ans
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(head)
# param_1 = obj.getRandom()