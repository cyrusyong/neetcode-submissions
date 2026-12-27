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
            if s[i] not in seen:
                seen[s[i]] = i
            elif s[i] in seen:
                if seen[s[i]] >= left_ptr:
                    left_ptr = seen[s[i]] + 1
                    seen[s[i]] = i
                else:
                    seen[s[i]] = i

            if i - left_ptr + 1 > max_len:
                max_len = i - left_ptr + 1

        return max_len
            
 





