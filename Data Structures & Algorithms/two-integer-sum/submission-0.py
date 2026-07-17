class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen_map = {}  # Renamed for safety
    
        for i in range(len(nums)):
            # Fix: Use 'transactions' (plural)
            element_to_find = target - nums[i]
        
            if element_to_find in seen_map:
                # Fix: Return smaller index (stored one) first
                return [seen_map[element_to_find], i]
            
            # Add current number and index to map
            seen_map[nums[i]] = i
        
        return [] # Should not reach here based on problem constraints