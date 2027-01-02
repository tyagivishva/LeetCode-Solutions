class Solution(object):
    def spiralOrder(self, matrix):
        # Matrix Empty 
        if not matrix or not matrix[0]:
            return []
        
        result = []
        row = len(matrix)
        col = len(matrix[0])
        top, left = 0, 0
        bottom, right = row - 1, col - 1

        while(top <= bottom and left <= right):
            # Move Left to Right
            for i in range(left, right + 1):
                result.append(matrix[top][i])
            top += 1

            # Move Top to Bottom 
            for i in range(top, bottom + 1):
                result.append(matrix[i][right])
            right -= 1

            # Move Right to Left
            if top <= bottom:
                for i in range(right, left - 1, - 1):
                    result.append(matrix[bottom][i])
                bottom -= 1
            
            # Move Bottom to Top 
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])
                left += 1
        return result 



        
        

        