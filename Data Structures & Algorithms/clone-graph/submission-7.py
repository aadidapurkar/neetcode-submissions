"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import deque
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        startingNodeVal = node.val if node else None
        copyGraph : dict[int, Node] = {}
        visited : dict[Node, None]= {}
        q = deque()
        q.append(node) if node else None
        iterCount = 0
        while q:
            # if iterCount >= 10:
            #     break
            curr = q.popleft()
            if curr in visited:
                pass
            print(f"Popped {curr.val}")
            # 1 - adding the popped node to the copy graph
            if curr.val in copyGraph:
                print(f"\t\t Detected already exist in coppy")
                # Already exists in copy, no need to add this node
                pass
            else:
                # Doesn't exist, add this node
                print(f"\t\t Adding {curr.val} to copy")
                copyGraph[curr.val] = Node(curr.val)

            # 2 - creating copies of all its neighbours and linking them to the popped node
            for neighbour in curr.neighbors:
                if neighbour.val in copyGraph:
                    print(f"\t\t Neighbour {neighbour.val} already in copy")
                    pass
                else:
                    # Create a copy of the neighbour
                    print(f"\t\t Creating copy of {curr.val}'s neighbour {neighbour.val}")
                    copyGraph[neighbour.val] = Node(neighbour.val)
                # Add the neighbour to node's neighbour list
                print(f"\t\t Adding {neighbour.val} as neighbour of {curr.val}")
                if copyGraph[neighbour.val] not in copyGraph[curr.val].neighbors:
                    copyGraph[curr.val].neighbors.append(copyGraph[neighbour.val])

            # 3 - adding all neighbours of popped node to the queue
            for neighbour in curr.neighbors:
                if neighbour not in visited:
                    print(f"\t\t Adding {neighbour.val} to queue")
                    q.append(neighbour)
                    visited[curr] = None
                    #print(f"Queue state {q}")
            iterCount += 1

        return copyGraph[startingNodeVal] if startingNodeVal else None