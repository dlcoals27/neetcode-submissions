class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict_s = {}
        dict_t = {}
        for i in s:
            if i in dict_s:
                dict_s[i] = dict_s[i] + 1
            else:
                dict_s[i] = 1
        for j in t:
            if j in dict_t:
                dict_t[j] = dict_t[j] + 1
            else:
                dict_t[j] = 1
        return dict_t == dict_s

        