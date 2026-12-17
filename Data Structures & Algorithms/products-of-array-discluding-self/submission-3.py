class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_mul = [1] * len(nums)
        suffix_mul = [1] * len(nums)
        n = len(nums)

        prefix_mul[0] = nums[0]
        suffix_mul[-1] = nums[-1]

        for i in range(1, n):
            prefix_mul[i] = prefix_mul[i-1] * nums[i]
        
        for i in range(n-2, -1, -1):
            suffix_mul[i] = suffix_mul[i+1] * nums[i]
        
        
        output = [0] * len(nums)

        output[0] = suffix_mul[1]
        output[-1] = prefix_mul[n-2]

        for i in range(1, n-1):
            output[i] = prefix_mul[i-1] * suffix_mul[i+1]
        
        return output
        
        
        