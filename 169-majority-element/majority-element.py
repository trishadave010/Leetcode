
class Solution(object):
    def majorityElement(self, nums):



        candidate = None
        count = 0

        for x in nums:
            if count == 0:
                candidate = x

            if x == candidate:
                count += 1
            else:
                count -= 1

        # Pass 2: verify the candidate
        freq = 0
        for x in nums:
            if x == candidate:
                freq += 1

        if freq > len(nums) // 2:
            return candidate

        return -1  # no majority element


