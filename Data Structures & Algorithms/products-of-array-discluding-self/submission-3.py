class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        postfix = [1] * len(nums)
        output = [1] * len(nums)

        for i in range(1, len(nums)):
            if i == 1:
                prefix[i] = nums[0]
            else:
                prefix[i] = nums[i - 1] * prefix[i - 1]

        for i in range(len(nums) - 1, -1, -1):
            if (i == len(nums) - 1):
                postfix[i] = 1
            elif (i == len(nums) - 2):
                postfix[i] = nums[i + 1]
            else:
                postfix[i] = nums[i + 1] * postfix[i + 1]

        for i in range(len(nums)):
            output[i] = prefix[i] * postfix[i]
        

        return output