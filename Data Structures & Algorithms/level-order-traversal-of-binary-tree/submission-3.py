class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        if not root:                      # 1. arbre vide → []
            return res
        file = deque([root])
        while file:
            niveau = []
            for _ in range(len(file)):
                node = file.popleft()
                niveau.append(node.val)   # 2. la valeur, pas le nœud
                if node.left:             # 3. aucun None n'entre dans la file
                    file.append(node.left)
                if node.right:
                    file.append(node.right)
            res.append(niveau)
        return res