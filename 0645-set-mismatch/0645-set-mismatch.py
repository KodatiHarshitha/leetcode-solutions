class Solution(object):
    def findErrorNums(self, nums):
        freq = {}

        for i in nums:
            freq[i] = freq.get(i, 0) + 1

        d = 0
        m = 0

        for i in range(1, len(nums)+1):
            if freq.get(i, 0) == 2:
                d = i
            elif freq.get(i, 0) == 0:
                m = i

        return [d, m]