class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        t_dict={}
        complement_num=0
        t_list=[]
        for i,e in enumerate(nums):
            complement_num=target-e
            if complement_num in t_dict:
                return [t_dict[complement_num],i]
            t_dict[e]=i