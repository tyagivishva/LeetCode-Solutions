class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        count = 0
        max_count = 0

        for i in range(0, n):
            # Updates the count if there is 1
            if(nums[i]):
                count += 1

            #Update the max counter
            else:
                max_count = max(max_count, count)
                count = 0
        # Return max count, checking max in case the longest sequence was at the end
        return max(max_count, count)
        