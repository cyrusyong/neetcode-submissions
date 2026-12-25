class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ''.join([char.lower() for char in s if char.isalnum()])
        temp = []
        for i in range(len(s) - 1, -1, -1):
            if (s[i].isalnum()):
                temp.append(s[i].lower())
            
        return clean == (''.join(temp))