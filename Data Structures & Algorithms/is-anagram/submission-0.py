class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        s_length = len(s)
        t_length = len(t)

        if s_length != t_length :
            return False
        
        count_s= {}
        count_t= {}
        for char in s :
            count_s[char] =count_s.get(char,0) +1 
        for char in t :
            count_t[char] = count_t.get(char,0) +1
        
        if count_s == count_t :
            return True
        else :
            return False
        
        return False

        