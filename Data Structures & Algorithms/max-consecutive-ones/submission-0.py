class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_count = 0
        curr_count = 0

        for num in nums:
            if num == 1:
                curr_count += 1

                if curr_count > max_count:
                    max_count = curr_count
            else:
                curr_count = 0
        
        return max_count