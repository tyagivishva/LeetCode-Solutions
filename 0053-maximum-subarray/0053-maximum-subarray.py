class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        total = 0
        maxi = float("-inf")

        # Checks the maximum sub array 
        for i in range(n):
            # Add the total to the consecutive numbers 
            total += nums[i]
            # Updating max if current total is bigger than max
            maxi = max(maxi, total)

            # Make Total 0 if its negative
            if(total < 0):
                total = 0
        
        return maxi