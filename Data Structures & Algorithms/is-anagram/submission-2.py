class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_freq = dict()
        t_freq = dict()

        if (len(s) != len(t)):
            return False

        for index in range(len(s)):
            if s[index] not in s_freq:
                s_freq[s[index]] = 1
            else:
                s_freq[s[index]] += 1

            if t[index] not in t_freq:
                t_freq[t[index]] = 1
            else:
                t_freq[t[index]] += 1

        return s_freq == t_freq