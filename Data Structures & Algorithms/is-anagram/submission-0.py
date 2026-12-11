
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = {}
        t_dict = {}

        for ch in s:
            if ch in s_dict:
                s_dict[ch] += 1
            else:
                s_dict[ch] = 1

        for ch in t:
            if ch in t_dict:
                t_dict[ch] += 1
            else:
                t_dict[ch] = 1

        if len(s_dict) != len(t_dict):
            return False

        for key in s_dict:
            if key not in t_dict:
                return False

            if s_dict[key] != t_dict[key]:
                return False

        return True
