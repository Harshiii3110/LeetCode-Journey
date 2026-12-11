
class Solution(object):
    def canBeEqual(self, target, arr):
        freq = {}

        for num in target:
            freq[num] = freq.get(num, 0) + 1

        for num in arr:
            freq[num] = freq.get(num, 0) - 1

        for count in freq.values():
            if count != 0:
                return False

        return True
