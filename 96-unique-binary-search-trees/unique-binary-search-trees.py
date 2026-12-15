
class Solution:
    def numTrees(self, n: int) -> int:
        @cache
        def fun(n):
            if n <= 1:
                return 1

            ans = 0
            for i in range(1, n+1):
                c1 = fun(i-1)
                c2 = fun(n-i)
                ans += c1*c2

            return ans

        return fun(n)
