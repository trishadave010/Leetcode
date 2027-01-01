class Solution(object):
    def maxProduct(self, nums):

        cur_max = cur_min = best = nums[0]

        for x in nums[1:]:
            # a negative number swaps max and min
            if x < 0:
                cur_max, cur_min = cur_min, cur_max

            cur_max = max(x, cur_max * x)
            cur_min = min(x, cur_min * x)
            best = max(best, cur_max)

        return best



        """
        :type nums: List[int]
        :rtype: int
        """
        