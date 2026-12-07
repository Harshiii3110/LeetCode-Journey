
import random
import bisect

class Solution:

    def __init__(self, rects):
        self.rects = rects
        self.prefix = []
        total = 0

        for a, b, x, y in rects:
            points = (x - a + 1) * (y - b + 1)
            total += points
            self.prefix.append(total)

    def pick(self):
        k = random.randint(1, self.prefix[-1])

        index = bisect.bisect_left(self.prefix, k)

        a, b, x, y = self.rects[index]

        previous = self.prefix[index - 1] if index > 0 else 0

        k -= previous + 1

        width = x - a + 1

        row = k // width
        col = k % width

        return [a + col, b + row]

# Your Solution object will be instantiated and called as such:
# obj = Solution(rects)
# param_1 = obj.pick()
