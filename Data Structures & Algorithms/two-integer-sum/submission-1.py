class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sum_target = dict()

        for index, num in enumerate(nums):
            if (target - num) not in sum_target:
                sum_target[num] = index
            else:
                return [sum_target[target-num], index]