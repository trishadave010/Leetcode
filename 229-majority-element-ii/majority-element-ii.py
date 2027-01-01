class Solution(object):
    def majorityElement(self, nums):

        c1, c2 = None, None
        cnt1, cnt2 = 0, 0

        # Pass 1: find two candidates
        for x in nums:
            if cnt1 > 0 and x == c1:
                cnt1 += 1
            elif cnt2 > 0 and x == c2:
                cnt2 += 1
            elif cnt1 == 0:
                c1, cnt1 = x, 1
            elif cnt2 == 0:
                c2, cnt2 = x, 1
            else:
                cnt1 -= 1
                cnt2 -= 1

        # Pass 2: verify by counting the whole array
        result = []
        for c, cnt in ((c1, cnt1), (c2, cnt2)):
            if cnt > 0 and nums.count(c) > len(nums) // 3:
                result.append(c)

        return result




        