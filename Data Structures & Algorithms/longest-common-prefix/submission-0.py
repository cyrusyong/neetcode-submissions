class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0]

        for word in strs:
            len_prefix = len(prefix)

            while word[0:len(prefix)] != prefix:
                print(f"{word[0:len_prefix]} is not {prefix}")
                len_prefix -= 1
                prefix = prefix[0:len_prefix]
            

        return prefix
                
