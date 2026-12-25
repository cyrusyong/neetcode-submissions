class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        res = set()

        for word in words:
            for i in range(len(words)):
                if words[i] == word:
                    continue
                
                if word in words[i]:
                    res.add(word)


        return list(res)