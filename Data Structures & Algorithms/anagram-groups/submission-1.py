class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = dict()

        for word in strs:
            sorted_word = ''.join(sorted(word))

            if sorted_word not in groups:
                groups[sorted_word] = []
                groups[sorted_word].append(word)
            else:
                groups[sorted_word].append(word)

        result = []

        for word_list in groups.values():
            temp = []
            for word in word_list:
                temp.append(word)
            result.append(temp)
            
        return result