
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        d = {v:i for i,v in enumerate(inorder)}
        i = 0

        def fun(l, r):
            nonlocal i

            if l > r:
                return None

            root = TreeNode(preorder[i])
            k = d[preorder[i]]
            i += 1

            root.left = fun(l, k-1)
            root.right = fun(k+1, r)

            return root

        return fun(0, len(inorder)-1)
