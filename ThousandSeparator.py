
class Solution(object):
    def thousandSeparator(self, n):
        s = str(n)
        result = ""
        count = 0

        for i in range(len(s) - 1, -1, -1):
            result += s[i]
            count += 1

            if count == 3 and i != 0:
                result += "."
                count = 0

        return result[::-1]
