class Solution(object):
    def dominantIndices(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        suffix_sum = 0
        count = 0

        for i in range(n - 1, -1, -1):
            if i < n - 1:
                if nums[i] * (n - i - 1) > suffix_sum:
                    count += 1

            suffix_sum += nums[i]

        return count
