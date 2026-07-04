class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        t_map={}
        for e in s:
            t_map[e]=t_map.get(e,0)+1
        
        for k in t:
            if k in t_map:
                if t_map[k]>0:
                    t_map[k] -=1
                else:
                    return False
        return all(value==0 for value in t_map.values())