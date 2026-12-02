class Solution(object):
    def binaryGap(self, n):
        """
        :type n: int
        :rtype: int
        """
        binary = bin(n)[2:]

        previous = -1
        max_distance = 0

        for i in range(len(binary)):
            if binary[i] == '1':
                if previous != -1:
                    max_distance = max(max_distance, i - previous)

                previous = i

        return max_distance
