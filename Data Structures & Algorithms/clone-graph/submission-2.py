# Definition for a Node.
from collections import deque


# class Node:
#     def __init__(self, val = 0, neighbors = None):
#         self.val = val
#         self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        create = {1: Node(1)}
        visit = set()
        q = deque()
        q.append(node)

        while q:
            node = q.popleft()
 
            if node.val in visit:
                continue
            current_node = create[node.val]
            
            visit.add(node.val)
            for neigh in node.neighbors:
                if neigh.val not in create.keys():
                    create[neigh.val] = Node(neigh.val)
                current_node.neighbors.append(create[neigh.val])
                q.append(neigh)
        return create[1]
