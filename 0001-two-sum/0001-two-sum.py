class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[2,7,11,15]
        :type target: 9
        :rtype: List[4]
        """
        dic={}
        for i in range (len(nums)):
            if nums[i] in dic:
                return[dic[nums[i]],i]
            else:
                dic[target-nums[i]]=i

        