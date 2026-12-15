class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        dict_s = {}
        dict_t = {}

        for letter_s, letter_t in zip(s,t):
            dict_s[letter_s] = dict_s.get(letter_s, 0) + 1
            dict_t[letter_t] = dict_t.get(letter_t, 0) + 1
        
        return dict_s == dict_t