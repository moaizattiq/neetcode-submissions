class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest=0
        seen=set()

        #make the set 
        for n in nums:
            seen.add(n)
        
        for n in seen:
            if n-1 not in seen:
                count=1
                while n+1 in seen:
                    count += 1
                    n += 1
                longest=max(count,longest)
        return longest 

        