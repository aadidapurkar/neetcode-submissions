# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        # parse input ll
        arr = []
        curr = head
        while curr is not None:
            arr.append(curr.val)
            curr = curr.next

        # reverse
        arr.reverse()

        # create output ll
        if not arr:
            return None
        outputLLHead = ListNode()
        currOutput = outputLLHead
        for i, n in enumerate(arr):
            currOutput.val = n
            if i < len(arr) - 1:
                nextNode = ListNode()
                currOutput.next = nextNode
                currOutput = currOutput.next
    
        return outputLLHead
