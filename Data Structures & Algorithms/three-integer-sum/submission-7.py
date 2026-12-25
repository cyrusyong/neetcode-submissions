class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans_list = []

        for first_idx in range(len(nums) - 2):
            ptr1 = first_idx + 1
            ptr2 = len(nums) - 1
            target = -nums[first_idx]

            while ptr1 < ptr2:
                if nums[ptr1] + nums[ptr2] < target:
                    ptr1 += 1
                    continue
                if nums[ptr1] + nums[ptr2] > target:
                    ptr2 -= 1
                    continue
                if nums[ptr1] + nums[ptr2] == target:
                    if [nums[first_idx], nums[ptr1], nums[ptr2]] not in ans_list:
                        ans_list.append([nums[first_idx], nums[ptr1], nums[ptr2]])
                    ptr1 += 1

        return ans_list