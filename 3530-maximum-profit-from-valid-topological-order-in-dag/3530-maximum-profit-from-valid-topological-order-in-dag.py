class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u
        full_mask = 1 << n
        dp = [-1] * full_mask
        dp[0] = 0
        for mask in range(full_mask):
            cur = dp[mask]
            if cur == -1:
                continue
            pos = mask.bit_count() + 1
            rem = (full_mask - 1) ^ mask
            while rem:
                lowbit = rem & -rem
                v = lowbit.bit_length() - 1
                if (mask & prereq[v]) == prereq[v]:
                    next_mask = mask | lowbit
                    val = cur + score[v] * pos
                    if val > dp[next_mask]:
                        dp[next_mask] = val
                rem ^= lowbit
        return dp[full_mask - 1]


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna