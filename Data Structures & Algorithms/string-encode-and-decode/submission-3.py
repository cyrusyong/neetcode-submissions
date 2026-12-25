class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []

        for word in strs:
            result.append(f"{len(word)}#")
            for letter in word:
                result.append(letter)

        return ''.join(result)

    def decode(self, s: str) -> List[str]:

        result = []
        i = 0

        while i < len(s):
            length = int(s[i:s.index('#', i)])
            result.append(s[s.index('#', i) + 1 : s.index('#', i) + 1 + length])
            i = s.index('#', i) + 1 + length
        
        return result