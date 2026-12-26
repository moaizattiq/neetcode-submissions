class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        final=[]
        dictt=defaultdict(list)
        for s in strs:
            sorts="".join(sorted(s))
            dictt[sorts].append(s)
        for value in dictt.values():
            final.append(value)
        return final