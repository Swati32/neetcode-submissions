class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        heights.append(0) # dummy node
        stack = []

        '''
         We store in monotonically increasing order. Once we encounter a height less than stack top, 
         we pop and calculate with width i - idx cause it will take care of area when going from left 
         to right. So for example if heights are say 1, 6, 7. At 6 width will be 3-1 = 2. Area will
         be 6 * 2 = 12. 

         Now on flip side, since we put smaller new height on top of stack. it can go all the way 
         way back till last popped index. So when we put this new smaller height on top of stack we
         start with last index popped for which height was greater than new smaller height.
        '''
        for i, h in enumerate(heights):
            start = i 
            while stack and h < stack[-1][1]: 
                idx, height = stack.pop()
                width = i - idx
                max_area = max(max_area, height * width)
                start = idx

            stack.append((start, h))

        return max_area

            
            
        

        