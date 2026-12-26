class Solution:
    def minWindow(self, s: str, t: str) -> str:

        #build a dictionary to see whats in t with counts 
        dictt={}
        for c in t:
            dictt[c]=dictt.get(c,0)+1
        
        ## variables 
        l=0
        best=len(s)+1
        out=""
        dicts={}
        ##go through string s keep increasing r if the they are the not the same once the window is valid compare to best and then keep strinking
        ## keep increaing r 
        for r in range(len(s)):
            #add the new character intto counter dict
            dicts[s[r]]=dicts.get(s[r],0)+1
            ## see if they are equal
            equal = True
            for c,i in dictt.items():
                if dicts.get(c,0) < i:
                    equal = False
            #if they are equal then compare the window left with shortest string we have gotten to far
            while equal:
                if (r-l+1) < best:
                    best = r-l+1
                    out=s[l:r+1]
                dicts[s[l]] -= 1
                l += 1
                for c,i in dictt.items():
                    if dicts.get(c,0) < i:
                        equal=False

        ## return the output 
        return out



        