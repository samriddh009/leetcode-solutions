class Solution:
    def generateTrees(self, n: int):

        def fun(s, e):
            if s > e:
                return [None]

            ans = []

            for i in range(s, e + 1):
                left = fun(s, i - 1)
                right = fun(i + 1, e)

                for l in left:
                    for r in right:
                        root = TreeNode(i)
                        root.left = l
                        root.right = r
                        ans.append(root)

            return ans

        return fun(1, n)