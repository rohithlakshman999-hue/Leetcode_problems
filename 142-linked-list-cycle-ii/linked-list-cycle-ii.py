# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def detectCycle(self, head):
        temp=head
        fast=head
        i=0
        while fast is not None and fast.next is not None:
            temp=temp.next
            fast=fast.next.next
            if temp==fast:
                temp=head
                
                while temp!=fast:
                    temp=temp.next
                    fast=fast.next
                return temp
        return None
        

