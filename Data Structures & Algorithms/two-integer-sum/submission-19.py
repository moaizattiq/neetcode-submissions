class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dictt={}
        for i,n in enumerate(nums):
            needed=target-n
            if needed in dictt:
                return [dictt[needed],i]
            dictt[n]=i
            
        