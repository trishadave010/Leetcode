class Solution(object):
    def maxSubArray(self, nums):

        total = 0
        maximum = float('-inf')

        for x in nums:
            total += x
            maximum = max(maximum, total)  # update BEFORE resetting

            if total < 0:
                total = 0

        return maximum



   