class Solution(object):
    def minDays(self, bloomDay, m, k):
    
        if m * k > len(bloomDay):
            return -1

        low, high = min(bloomDay), max(bloomDay)
        ans = -1

        while low <= high:
            mid = (low + high) // 2   # guess for the day

            # count bouquets possible on day mid
            bouquets = 0
            streak = 0                # consecutive bloomed flowers
            for b in bloomDay:
                if b <= mid:
                    streak += 1
                    if streak == k:
                        bouquets += 1
                        streak = 0    # these k flowers are used up
                else:
                    streak = 0        # unbloomed flower breaks the chain

            if bouquets >= m:
                ans = mid          # mid works, save it
                high = mid - 1     # try an earlier day
            else:
                low = mid + 1      # need to wait longer

        return ans
        