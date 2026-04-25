# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, r: Optional[TreeNode]) -> bool:
        print(f"Checking balance of {r.val if r else None}")
        heightLeft = self.getHeight(r.left) if (r and r.left) else 0
        heightRight = self.getHeight(r.right) if (r and r.right) else 0
        print(f"\t Found heightLeft {heightLeft} heightRight {heightRight}")
        if abs(heightRight - heightLeft) <= 1:
            # Continue search recursively
            print(f"\t\t Continuing search on Left {"L" if (r and r.left) else None} Right {"R" if (r and r.right) else None}")
            resL = self.isBalanced(r.left) if (r and r.left) else None
            if resL is False:
                print(f"\t\t\t Detected imbalance on left child")
                return False
            
            resR = self.isBalanced(r.right) if (r and r.right) else None
            if resR is False:
                print(f"\t\t\t Detected imbalance on right child")
                return False
        else:
            return False
        return True
    
    def getHeight(self, r) -> int:
        if r is None:
            return 0
        return 1 + max(
            self.getHeight(r.left) if r.left else 0,
            self.getHeight(r.right) if r.right else 0
        )