class Solution:

    def encode(self, strs: List[str]) -> str:

        encoded = ""
        for word in strs:
            length = len(word)
            encoded += str(length) + "#" + word

        return encoded

    def decode(self, s: str) -> List[str]:
        
        i = 0
        result = []

        while i < len(s):
            j = i

            while s[j] != "#":
                j += 1
            
            lengthToDecode = int(s[i:j])
            start = j + 1
            end = lengthToDecode + start

            result.append(s[start:end])

            i = end

        return result