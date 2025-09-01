from typing import List

def shift_zeros_to_the_end(nums: List[int]) -> None:
    # Position for next non-zero element
    non_zero_pos = 0
    
    # Move all non-zero elements to the front
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[non_zero_pos] = nums[i]
            non_zero_pos += 1
    
    # Fill the remaining positions with zeros
    while non_zero_pos < len(nums):
        nums[non_zero_pos] = 0
        non_zero_pos += 1