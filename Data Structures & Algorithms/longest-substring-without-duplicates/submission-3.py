class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        slow_ptr = 0
        max_len = 0
        characters = set()

        for char in s:
            while char in characters:
                characters.remove(s[slow_ptr])
                slow_ptr += 1
            
            characters.add(char)

            if len(characters) > max_len:
                max_len = len(characters)
        
        return max_len