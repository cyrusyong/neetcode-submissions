class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans_list = []
        prev_num = None

        for first_idx in range(len(nums) - 2):
            if nums[first_idx] == prev_num:
                continue
            
            prev_num = nums[first_idx]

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
                    prev_ptr1_num = nums[ptr1]
                    prev_ptr2_num = nums[ptr2]

                    ans_list.append([nums[first_idx], nums[ptr1], nums[ptr2]])
                    
                    while (nums[ptr1] == prev_ptr1_num and ptr1 < ptr2):
                        ptr1 += 1
                    while (nums[ptr2] == prev_ptr2_num and ptr1 < ptr2):
                        ptr2 -= 1

        return ans_list