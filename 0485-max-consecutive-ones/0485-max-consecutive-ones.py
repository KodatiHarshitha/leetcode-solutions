class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        t=0
        max_count=0
        for i in nums:
            if i ==1:
                t+=1
                max_count=max(max_count,t)
            else:
                t=0
                    
        return max_count        