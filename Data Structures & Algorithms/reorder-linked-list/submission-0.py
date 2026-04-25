# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        l1 = head
        midNode = self.findMidLL(head)
        midNext = midNode.next
        midNode.next = None
        l2 = self.reverseLL(midNext)
        print(f" l1 length {self.getLength(l1)} | {self.printLL(l1)} \n l2 length {self.getLength(l2)} | {self.printLL(l2)}")
        self.merge(l1, l2)
        print(self.printLL(l1))    
    def merge(self, l1, l2):
        currL1, currL2 = l1, l2
        while currL1 and currL2:
            tmp1 = currL1.next
            currL1.next = currL2
            tmp2 = currL2.next
            currL2.next = tmp1
            currL1 = tmp1
            currL2 = tmp2      
    def getLength(self, h):
        l, curr = 0,h 
        while curr:
            l += 1
            curr = curr.next
        return l
    def findMidLL(self, h):
        slow, fast = h, h
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        return slow

    def reverseLL(self, h):
        prev, curr = None, h
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
        return prev
    
    def printLL(self, h):
        res = ""
        curr = h
        while curr:
            res += f" {curr.val}"
            curr = curr.next
        return res