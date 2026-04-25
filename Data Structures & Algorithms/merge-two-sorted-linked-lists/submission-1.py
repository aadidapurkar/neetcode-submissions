# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        ptrL1, ptrL2 = list1, list2
        mergedHead, ptrMerged = None, None

        while not (ptrL1 is None and ptrL2 is None):
            # Case L1 exhaust just append L2 until down
            if ptrL1 is None:
                if ptrMerged is None:
                    mergedHead = ListNode(ptrL2.val)
                    ptrMerged = mergedHead
                    ptrL2 = ptrL2.next
                else:
                    ptrMerged.next = ListNode(ptrL2.val)
                    ptrMerged = ptrMerged.next
                    ptrL2 = ptrL2.next

            # Case L2 exhaust just append L2 until down
            elif ptrL2 is None:
                if ptrMerged is None:
                    mergedHead = ListNode(ptrL1.val)
                    ptrMerged = mergedHead
                    ptrL1 = ptrL1.next
                else:
                    ptrMerged.next = ListNode(ptrL1.val)
                    ptrMerged = ptrMerged.next
                    ptrL1 = ptrL1.next

            # Case neither list exhausted, so compare
            else:
                if ptrL1.val <= ptrL2.val:
                    if ptrMerged is None:
                        mergedHead = ListNode(ptrL1.val)
                        ptrMerged = mergedHead
                        ptrL1 = ptrL1.next
                    else:
                        ptrMerged.next = ListNode(ptrL1.val)
                        ptrMerged = ptrMerged.next 
                        ptrL1 = ptrL1.next
                else:
                    if ptrMerged is None:
                        mergedHead = ListNode(ptrL2.val)
                        ptrMerged = mergedHead
                        ptrL2 = ptrL2.next
                    else:
                        ptrMerged.next = ListNode(ptrL2.val)
                        ptrMerged = ptrMerged.next
                        ptrL2 = ptrL2.next

        return mergedHead