class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        start_ptr = 0
        end_ptr = len(numbers) - 1

        while (True):
            if numbers[start_ptr] + numbers[end_ptr] > target:
                end_ptr -= 1
                continue
            elif numbers[start_ptr] + numbers[end_ptr] < target:
                start_ptr += 1
                continue
            else:
                break
        
        return [start_ptr + 1, end_ptr + 1]