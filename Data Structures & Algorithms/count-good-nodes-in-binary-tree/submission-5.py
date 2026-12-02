# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def count(n,max_so_far):
            if not n:
                return 0
            else:
                count_left = count(n.left,max(max_so_far,n.val))
                count_right = count(n.right,max(max_so_far,n.val))

                return count_left + count_right+int(n.val>=max_so_far)
        return count(root,-1000)
        
        