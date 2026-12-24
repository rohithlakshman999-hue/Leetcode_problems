class ListNode:
    def __init__(self,val):
        self.val=val
        self.next=None

class MyHashSet(object):

    def __init__(self):
        self.size=10
        self.bucket=[None]*self.size

    def add(self, key):
        index=key%self.size
        cur=self.bucket[index]
        while cur:
            if cur.val==key:
                return 
            cur=cur.next
        newNode=ListNode(key)
        newNode.next=self.bucket[index]
        self.bucket[index]=newNode
    
        

    def remove(self, key):
        index=key%self.size
        cur=self.bucket[index]
        prev=None
        while cur:
            if cur.val==key:
                if prev is None:
                    self.bucket[index]=cur.next
                else:
                    prev.next=cur.next
            prev=cur
            cur=cur.next

    def contains(self, key):
        index=key%self.size
        cur=self.bucket[index]
        while cur:
            if cur.val==key:
                return True
            cur=cur.next
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)