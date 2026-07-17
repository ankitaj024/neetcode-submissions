class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0 
        max_length = 0
        seen = set()  # In Python, we initialize an empty set using set()
    
        for right in range(len(s)):
        # 1. Clear out duplicates BEFORE adding the new character
            while s[right] in seen:
                seen.remove(s[left])  # Discard the leftmost character from memory
                left += 1             # Contract the window
            
        # 2. Now it's guaranteed safe to ingest the unique character
            seen.add(s[right])
        
        # 3. Record your optimum window size
            current_length = right - left + 1
            max_length = max(max_length, current_length)
        
        return max_length