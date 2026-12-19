class Solution:
    def smallestDivisor(self, nums, threshold):
        low, high = 1, max(nums)
        ans = high

        while low <= high:
            mid = (low + high) // 2

            total = 0
            for n in nums:
                total += (n + mid - 1) // mid   # ceil(n / mid)

            if total <= threshold:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans