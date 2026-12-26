class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded=""
        for s in strs:
            lenght=len(s)
            encoded=encoded+str(lenght)+"#"+s
        return encoded
    def decode(self, s: str) -> List[str]:
        decoded=[]
        l=0
        while l < len(s):
            r=l
            while s[r] != "#":
                r += 1
            lenght=int(s[l:r])
            decoded.append(s[r+1:r+1+lenght])
            l=r+1+lenght
        return decoded
            

