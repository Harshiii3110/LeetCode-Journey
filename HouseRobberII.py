class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)

        if n == 1:
            return nums[0]

        def robRange(start, end):
            prev2 = 0
            prev1 = 0

            for i in range(start, end):
                current = max(prev1, prev2 + nums[i])
                prev2 = prev1
                prev1 = current

            return prev1

        return max(robRange(0, n - 1), robRange(1, n))
