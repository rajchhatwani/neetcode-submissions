class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        t_map={}
        for e in nums:
            if e not in t_map:
                t_map.setdefault(e)
            elif e in t_map:
                return True
        return False