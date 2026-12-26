class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left_ptr = 0
        right_ptr = len(heights) - 1
        max_height = (right_ptr - left_ptr) * min(heights[right_ptr], heights[left_ptr])

        while left_ptr < right_ptr:
            if heights[left_ptr] < heights[right_ptr]:
                left_ptr += 1
            elif heights[left_ptr] > heights[right_ptr]:
                right_ptr -= 1
            else: # if they are equal
                right_ptr -= 1

            curr_height = (right_ptr - left_ptr) * min(heights[right_ptr], heights[left_ptr])
            if curr_height > max_height:
                max_height = curr_height


        return max_height