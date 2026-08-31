class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        longest=1
        current=1
        nums.sort()
        for i in range(1,len(nums)):
            if nums[i]== nums[i-1]+1:
                current += 1
            elif nums[i]== nums[i-1]:
                continue
            else:
                current=1
            longest=max(longest,current)
        return longest





        