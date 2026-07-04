class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        t_dict={}
        complement_num=0
        t_list=[]
        for i,e in enumerate(nums):
            complement_num=target-e
            if complement_num in t_dict:
                t_list.append(i)
                t_list.append(nums.index(complement_num))
                t_list.sort()
                return t_list
            t_dict[e]=i