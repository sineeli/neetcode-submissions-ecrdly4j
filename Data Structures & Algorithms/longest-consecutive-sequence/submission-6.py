class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        nums.sort()
        length = 0
        max_len = 0
        i = 0
        n = len(nums)
        curr = nums[0]

        while i < n:
            if curr != nums[i]:
                length = 0
                curr = nums[i]

            while i < n and curr == nums[i]:
                i += 1
            
            length += 1
            curr += 1
            max_len = max(length, max_len)
        
        return max_len
