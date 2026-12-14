"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        new=Node(node.val)
        seen={node:new}
        def visit(node,copynode):
            if not node:
                return 
            else:
                for nodevoisin in node.neighbors:
                    if nodevoisin and nodevoisin not in seen:
                        newnode=Node(nodevoisin.val)
                        seen[nodevoisin]=newnode
                        visit(nodevoisin,newnode)
                    copynode.neighbors.append(seen[nodevoisin])
                    
        visit(node,new)
        return new 
                    


        