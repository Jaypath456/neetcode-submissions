class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for word in strs:
            encoded_string += str(len(word)) + "#" + word
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0
        while i<len(s):
            j = i
            
            while s[j] != '#':
                j +=1

         # 5#hello   
            length = int(s[i:j])

            word = s[j+1:j+length+1]
            decoded_strs.append(word)

            i = j+length + 1

        return decoded_strs



