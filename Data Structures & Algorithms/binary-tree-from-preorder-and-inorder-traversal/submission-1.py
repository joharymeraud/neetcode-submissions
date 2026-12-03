class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        pos = {val: i for i, val in enumerate(inorder)}   # valeur → indice dans l'infixe
        p = 0                                             # prochaine racine à lire dans le préfixe

        def build(lo, hi):          # construit le sous-arbre dont l'infixe est inorder[lo..hi]
            nonlocal p
            if lo > hi:             # bloc vide
                return None
            root = TreeNode(preorder[p])
            p += 1
            m = pos[root.val]       # position de la racine dans l'infixe
            root.left = build(lo, m - 1)    # gauche AVANT droite (ordre préfixe)
            root.right = build(m + 1, hi)
            return root

        return build(0, len(inorder) - 1)