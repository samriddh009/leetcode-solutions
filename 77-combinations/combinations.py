class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        ans = []

        def fun(i, temp):
            if len(temp) == k:
                ans.append(temp[:])
                return

            for j in range(i, n+1):
                temp.append(j)
                fun(j+1, temp)
                temp.pop()

        fun(1, [])
        return ans