class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        s = sum(nums)
        pre = 0
        ans = float('inf')
        idx = 0

        for i in range(n):
            pre += nums[i]

            left = pre // (i+1)
            right = (s-pre) // (n-i-1) if i != n-1 else 0

            diff = abs(left-right)

            if diff < ans:
                ans = diff
                idx = i

        return idx