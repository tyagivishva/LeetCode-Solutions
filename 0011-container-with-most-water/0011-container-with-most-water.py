class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        i = 0
        j = len(height) - 1
        max_vol = 0

        
        while(i < j):
            # Finding the current volume between two pointers 
            curr_vol = min(height[i] , height[j]) * (j - i)
            # If current volume is greater than max volume
            if(curr_vol > max_vol):
                max_vol = curr_vol
            # Increment i, incase height to the left is lesser 
            if(height[i] < height[j]):
                i += 1
            # Increment j, incase height to right is lesser 
            else: 
                j -= 1
        return max_vol
