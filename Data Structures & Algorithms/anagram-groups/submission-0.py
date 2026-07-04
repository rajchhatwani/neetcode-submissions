class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map={}
        for i,n in enumerate(strs):
            sort_str = "".join(sorted(n))
            temp_arr=[]
            if sort_str not in map:
                map[sort_str]=[]
            map[sort_str].append(n)
        return list(map.values())