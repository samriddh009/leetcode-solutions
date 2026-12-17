class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        st = set(nums)
        ans = 0

        for x in st:
            if x-1 not in st:
                cnt = 1
                while x+1 in st:
                    cnt += 1
                    x += 1

                ans = max(ans, cnt)

        return ans
