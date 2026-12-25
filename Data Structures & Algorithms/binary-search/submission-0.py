class Solution:
    def search(self, nums: List[int], target: int) -> int:
        search_nums = nums

        lower_idx = 0
        higher_idx = len(nums) - 1
        mid_idx = int(len(nums) / 2)
        count = len(nums)

        while count > 0:
            if (nums[mid_idx] == target):
                return mid_idx
            elif (nums[mid_idx] < target):
                lower_idx = mid_idx + 1
                mid_idx = (lower_idx + higher_idx) // 2
                count = int(count / 2)
            elif (nums[mid_idx] > target):
                higher_idx = mid_idx
                mid_idx = (lower_idx + higher_idx) // 2
                count = int(count / 2)

        return -1