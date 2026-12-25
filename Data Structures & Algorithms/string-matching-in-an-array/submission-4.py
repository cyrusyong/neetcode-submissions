class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        res = list()

        for word in words:
            if word in res:
                continue
            for i in range(len(words)):
                if words[i] == word:
                    continue
                
                if word in words[i] and word not in res:
                    res.append(word)


        return res