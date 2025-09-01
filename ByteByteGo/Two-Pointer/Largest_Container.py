from typing import List

def largest_container(heights: List[int]) -> int:
    max_water = 0
    left = 0
    right = len(heights) - 1
    
    while left < right:
        # Calculate width between the lines
        width = right - left
        # Height is limited by the shorter line
        current_height = min(heights[left], heights[right])
        # Calculate current area
        area = width * current_height
        # Update maximum area if current is larger
        max_water = max(max_water, area)
        
        # Move the pointer of the shorter line inward
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    
    return max_water