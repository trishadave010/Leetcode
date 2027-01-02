class Solution(object):
    def nextPermutation(self, nums):

        n = len(nums)
        i = n - 2

        # 1. find pivot
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1

        # 2. swap with next larger element
        if i >= 0:
            j = n - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]

        # 3. reverse the suffix
        l, r = i + 1, n - 1
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1