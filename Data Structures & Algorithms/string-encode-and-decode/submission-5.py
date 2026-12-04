class Solution:
    def encode(self, strs: List[str]) -> str:
        s = [f"{len(i)}.{i}" for i in strs]
        return ''.join(s)
    def decode(self, s: str) -> List[str]:
        decoded_s = []
        i = 0
        while i < len(s):
            p = s.find(".", i)
            n = int(s[i:p])
            decoded_s.append(s[p+1:p+1+n])
            i = p+1+n
        return decoded_s
