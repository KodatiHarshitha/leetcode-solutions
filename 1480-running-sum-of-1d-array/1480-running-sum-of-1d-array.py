
class Solution(object):
    def runningSum(self, nums):
        rev = 0
        result = []

        for i in range(len(nums)):
            rev = rev + nums[i]
            result.append(rev)

        return result
