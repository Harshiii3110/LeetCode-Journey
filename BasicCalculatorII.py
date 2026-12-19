
class Solution(object):
    def calculate(self, s):
        stack = []
        num = 0
        sign = '+'

        for i, ch in enumerate(s):
            if ch.isdigit():
                num = num * 10 + int(ch)

            if ch in '+-*/' or i == len(s) - 1:
                if sign == '+':
                    stack.append(num)
                elif sign == '-':
                    stack.append(-num)
                elif sign == '*':
                    stack[-1] *= num
                elif sign == '/':
                    value = abs(stack[-1]) // num
                    stack[-1] = -value if stack[-1] < 0 else value

                sign = ch
                num = 0

        return sum(stack)
