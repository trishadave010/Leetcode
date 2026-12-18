class Solution(object):
    def minEatingSpeed(self, piles, h):

        lo, hi = 1, max(piles)

        def hours_needed(k):
            total = 0
            for p in piles:
                total += (p + k - 1) // k   # ceil(p / k) using integers
            return total

        while lo < hi:
            mid = lo + (hi - lo) // 2
            if hours_needed(mid) <= h:
                hi = mid          # mid works, try slower
            else:
                lo = mid + 1      # mid too slow, need faster

        return lo
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        