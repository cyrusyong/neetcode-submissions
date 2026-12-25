class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        freq_map = dict()

        for i in range(len(text)):
            if text[i] in "balloon":
                
                if text[i] in freq_map:
                    freq_map[text[i]] += 1
                else:
                    freq_map[text[i]] = 1

            
        if 'l' in freq_map:
            freq_map['l'] //= 2
        
        if 'o' in freq_map:
            freq_map['o'] //= 2

        if freq_map.values() and len(freq_map.values()) == 5:
            return min(freq_map.values())
        else:
            return 0
