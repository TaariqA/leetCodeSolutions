import math
class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        '''
        takes the number of rows, calculates what the scramble
        will be depending on what 'line' of the zigzag you are on.
        im sure there is a name for this kind of algorithm, but drawing a few examples out with different numRows values really helps with visualizing a solution
        '''
        result = ""
        count = 0
        if numRows == 1:
            return s
        og_addon = (numRows) + (numRows - 2)
        curr_addon = (numRows) + (numRows - 2)
        for i in range(numRows):
            count = i
            while count < len(s):
                if i == 0 or i == numRows - 1:
                    result += s[count]
                    count += og_addon
                else:
                    result += s[count]
                    count += curr_addon
                    if count < len(s):
                        result += s[count]
                    count += (og_addon - curr_addon)
                    '''
                    result += s[count]
                    count += curr_addon
                    if count + (og_addon - curr_addon) < len(s):
                        result += s[count]
                        count += (og_addon - curr_addon)
                    '''
            curr_addon -= 2
        return result

        
            

    
        
        
