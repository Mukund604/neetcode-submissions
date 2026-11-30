class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedStr = ""
        for s in strs:
            strLen = len(s)
            encodedStr += str(strLen) + "#" + s
        
        print(encodedStr)
        return encodedStr
            

    def decode(self, s: str) -> List[str]:
        res, index = [],0

        while index < len(s):
            j = index
            
            while s[j] != "#":
                j+= 1
            
            length = int(s[index:j])

            index = j + 1
            j = index + length

            res.append(s[index:j])
            index = j
        return res


            
                
