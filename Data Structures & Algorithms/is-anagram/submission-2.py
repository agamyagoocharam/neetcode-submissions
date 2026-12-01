class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False
        s_dct,t_dct = {},{}
        for num in s:
            if num in s_dct:
                s_dct[num]+=1
            else:
                s_dct[num] = 1
        for num in t:
            if num in t_dct:
                t_dct[num]+=1
            else:
                t_dct[num] = 1
        return s_dct == t_dct
         