class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)

        # Checking the base case
        if(n == 1):
            return 1

        i = 0
        j = i + 1

        
        while(j < n):
            # When the elements are not same then swap
            if(nums[i] != nums[j]):
                i += 1
                nums[i], nums[j] = nums[j], nums[i]
            
            j += 1
        return i + 1