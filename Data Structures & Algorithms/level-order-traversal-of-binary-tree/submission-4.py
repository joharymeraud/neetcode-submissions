class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        if not root:                     
            return res
        file = deque([root])
        while file:
            niveau = []
            for _ in range(len(file)):
                node = file.popleft()
                niveau.append(node.val)   
                if node.left:             
                    file.append(node.left)
                if node.right:
                    file.append(node.right)
            res.append(niveau)
        return res