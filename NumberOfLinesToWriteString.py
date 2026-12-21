class Solution(object):
    def numberOfLines(self, widths, s):
        """
        :type widths: List[int]
        :type s: str
        :rtype: List[int]
        """
        lines = 1
        width = 0

        for ch in s:
            w = widths[ord(ch) - ord('a')]

            if width + w > 100:
                lines += 1
                width = w
            else:
                width += w

        return [lines, width]
