# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def getDecimalValue(self, head):
        temp=head
        result=0
        while temp is not None:
            result=result*2+temp.val
            temp=temp.next
        return result