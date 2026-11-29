# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res=[]
        if not root:
            return res
        liste=deque([root])
        while liste:
            n=len(liste)
            for i in range(n):
                node = liste.popleft()
                if node:
                    if node.left:
                        liste.append(node.left)
                    if node.right:
                        liste.append(node.right)
            res.append(node.val)
        return res

        