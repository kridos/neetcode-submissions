
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = defaultdict(list)

        for string in strs:
            arr = [0] * 26
            for ch in string:
                arr[ord(ch) - ord('a')] += 1

            map[str(arr)].append(string)

        return list(map.values())
