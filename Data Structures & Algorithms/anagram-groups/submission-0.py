class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = defaultdict(list)
    
        for s in strs:
            # 1. Initialize count array ONCE per word
            count = [0] * 26
        
            for char in s:
                # 2. Fill the array
                count[ord(char) - ord('a')] += 1
            
            # 3. Convert list to Tuple (to make it hashable)
            # 4. Append to the list, don't overwrite
            anagram_map[tuple(count)].append(s)
        
        # 5. Return just the grouped values
        return list(anagram_map.values())