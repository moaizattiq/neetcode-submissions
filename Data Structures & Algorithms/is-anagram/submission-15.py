class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dictt={}
        dicts={}
        for n in s:
            dicts[n]=dicts.get(n,0)+1
        for n in t:
            dictt[n]=dictt.get(n,0)+1
        return dictt == dicts
        
        