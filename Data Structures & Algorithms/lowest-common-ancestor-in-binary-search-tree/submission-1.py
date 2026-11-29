# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        liste=deque()
        liste.append(root)
        while liste:
            node=liste.pop()
            if node:
                if p.val <node.val and q.val <node.val:
                    liste.append(node.left)
                elif p.val >node.val and q.val >node.val:
                    liste.append(node.right)
                else:
                    return node
        return -1
        
            

        
                        