class Solution(object):
    def shipWithinDays(self, weights, days):
    
        low, high = max(weights), sum(weights)
        ans = high

        while low <= high:
            mid = (low + high) // 2   # guess for the ship capacity

            # count how many days this capacity needs
            days_needed = 1
            current_load = 0
            for w in weights:
                if current_load + w > mid:
                    days_needed += 1      # start a new day
                    current_load = w
                else:
                    current_load += w

            if days_needed <= days:
                ans = mid          # mid works, save it
                high = mid - 1     # try a smaller capacity
            else:
                low = mid + 1      # too small, need a bigger capacity

        return ans
    """
        :type weights: List[int]
        :type days: int
        :rtype: int
        """
        