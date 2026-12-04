class Solution:
    def encode(self, strs: List[str]) -> str:
        s = ""
        for i in strs:
            s += str(len(i)) + "." + i
        return s
    def decode(self, s: str) -> List[str]:
        decoded_s = []
        while s:
            n = ""
            p = 0
            for i in range(len(s)):
                if s[i] == ".":
                    p = i
                    break
                n += s[i]
            n = int(n)
            decoded_s.append(s[p+1:p+1+n])
            s = s[p+1+n:]
        return decoded_s
