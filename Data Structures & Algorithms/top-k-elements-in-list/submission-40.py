class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        listt=[[] for i in range(len(nums)+1)]
        dictt=defaultdict(int)
        final=[]
        for n in nums:
            dictt[n]=dictt.get(n,0)+1
        for i,v in dictt.items():
            listt[v].append(i)
        for i in range(len(listt)-1,0,-1):
            for num in listt[i]:
                    final.append(num)
                    if len(final) == k:
                        return final
        return final

        
        
            


        