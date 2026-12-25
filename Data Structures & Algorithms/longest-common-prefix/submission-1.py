class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0]

        for word in strs:
            len_prefix = len(prefix)

            while word[0:len(prefix)] != prefix:
                len_prefix -= 1
                prefix = prefix[0:len_prefix]
            

        return prefix
                
