class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        empty_idx = -1
        count = 0

        for idx, num in enumerate(nums):
            if num == val:
                nums[idx] = 101
                count += 1

                if empty_idx == -1:
                    empty_idx = idx

        nums.sort()
        print(nums)
        print(len(nums) - count)
        return len(nums) - count

        