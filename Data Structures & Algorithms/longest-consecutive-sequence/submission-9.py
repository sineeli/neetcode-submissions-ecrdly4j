class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        i = 0
        n = len(nums)
        nums_set = set(nums)
        max_len = 1
        while i < n:
            curr_len = 1
            curr = nums[i]
            while i < n and nums[i] - 1 not in nums_set and curr + 1 in nums_set:
                curr += 1
                curr_len += 1
            max_len = max(curr_len, max_len)
            i += 1
        
        return max_len



        
