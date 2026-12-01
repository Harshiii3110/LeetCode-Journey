class Solution(object):
    def findJudge(self, n, trust):
        """
        :type n: int
        :type trust: List[List[int]]
        :rtype: int
        """
        trust_given = [0] * (n + 1)
        trust_received = [0] * (n + 1)

        for a, b in trust:
            trust_given[a] += 1
            trust_received[b] += 1

        for i in range(1, n + 1):
            if trust_given[i] == 0 and trust_received[i] == n - 1:
                return i

        return -1
