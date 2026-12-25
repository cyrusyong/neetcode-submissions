class Solution:
    def arraySign(self, nums: List[int]) -> int:
        freq = {"neg": 0, "zero": 0, "pos": 0}

        for num in nums:
            if num < 0:
                freq["neg"] += 1
            elif num > 0:
                freq["pos"] += 1
            else:
                return 0

        if (freq["neg"] % 2) == 0:
            return 1
        else:
            return -1