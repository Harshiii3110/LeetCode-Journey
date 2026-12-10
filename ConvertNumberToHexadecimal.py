class Solution(object):
    def toHex(self, num):
        """
        :type num: int
        :rtype: str
        """
        if num == 0:
            return "0"

        hex_chars = "0123456789abcdef"
        num = num & 0xFFFFFFFF

        result = ""

        while num > 0:
            remainder = num & 15
            result = hex_chars[remainder] + result
            num >>= 4

        return result
