# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        mini=-1000000001 
        maxi=+1000000001 

        def isValid(n,mini,maxi):
            if not n:
                return True
            else:
                nval= mini<n.val<maxi
                return isValid(n.left,mini,n.val) and isValid(n.right,n.val,maxi) and nval
        return isValid(root,mini,maxi)


        


        