class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        if len(s) == 1:
            return 1
        
        left_ptr = 0
        right_ptr = 1
        max_len = 1

        seen = {s[0]: 0}

        for i in range(right_ptr, len(s)):
            if s[right_ptr] not in seen:
                seen[s[right_ptr]] = right_ptr
                right_ptr += 1
            elif s[right_ptr] in seen:
                if seen[s[right_ptr]] >= left_ptr:
                    left_ptr = seen[s[right_ptr]] + 1
                    seen[s[right_ptr]] = right_ptr
                    right_ptr += 1
                else:
                    seen[s[right_ptr]] = right_ptr
                    right_ptr += 1

            if right_ptr - left_ptr > max_len:
                max_len = right_ptr - left_ptr

        return max_len
            
 





