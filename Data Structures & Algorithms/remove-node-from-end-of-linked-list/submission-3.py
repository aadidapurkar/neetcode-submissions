# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Find length of LL
        l = self.getLength(head)
        print(f"length {l}")
        # Get number of node to remove
        j, i = l - n + 1, 1
        print(f"j {j} i {i}")
        curr, prev, resHead = head, head, head
        while curr:
            if i == 1 and j == 1 and not curr.next:
                return None
            if i == 1 and j == 1 and curr.next:
                resHead = curr.next
            if i == j:
                # delete this node
                prev.next = curr.next
                break
            else:
                # move rightwards
                prev = curr
                curr = curr.next
            i += 1
        
        return resHead


    def getLength(self, head):
        count, curr = 0, head
        while curr:
            count += 1
            curr = curr.next
        return count
