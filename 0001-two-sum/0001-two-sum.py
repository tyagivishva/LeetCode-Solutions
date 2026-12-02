class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        hash_map = dict()

        for i in range(0, len(nums)):
            # Remaining number
            rem = target - nums[i]
            # Return the list of index of the remaining number and its compliment if exists 
            if(rem in hash_map):
                return [i, hash_map[rem]]
            # Putting the array and its index in the hash map 
            hash_map[nums[i]] = i 
        