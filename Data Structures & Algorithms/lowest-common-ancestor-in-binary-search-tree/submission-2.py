# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # find p and q in the tree
        # find all ancestors of p and all ancestors of q (path taken)
        
        pathP, pathQ = self.findNodePath(root, p, {}, 0), self.findNodePath(root, q, {}, 0)
        lP, lQ = [], []
        invPathP, invPathQ = {value: key for key, value in pathP.items()}, {value: key for key, value in pathQ.items()}
        print(f"Path P {pathP}")
        for key, value in pathP.items():
            print(f"Depth {key} Node {value.val}")
            lP.append(value)
        print(f"Path Q {pathP}")
        for key, value in pathQ.items():
            print(f"Depth {key} Node {value.val}")
            lQ.append(value)
        

        # intersect the set of ancestors and 
        commonNodes = list(set(lP) & set(lQ))
        print(f"commonNodes {list(map(lambda n: n.val, commonNodes))}")

        # pick the one with the highest depth
        res = None
        maxD = float('-inf')
        for n in commonNodes:
            depth = invPathP[n] if n in invPathP else invPathQ[n]
            if depth > maxD:
                res = n
                maxD = depth
        return res

    def findNodePath(self, root, n, currPath, currDepth):
        #print(f"Trying to find path to {n.val}, currPath {list(map(self.getNodeVal, currPath))} currNode {root.val if root else None}")
        if not root:
            return None

        # Found
        currPath[currDepth] = root
        if root and root.val == n.val:
            #print(f"\t\tFound path")
            return currPath
        # Recursively search Left or Right
        if n.val < root.val and root.left:
            return self.findNodePath(root.left, n, currPath, currDepth+1)
        elif n.val > root.val and root.right:
            return self.findNodePath(root.right, n, currPath, currDepth+1)
        
        return None

    def getNodeVal(self, n):
        if n:
            return n.val
        else:
            return None 