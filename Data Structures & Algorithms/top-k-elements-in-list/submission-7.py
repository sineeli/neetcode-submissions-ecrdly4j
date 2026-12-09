class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_count = {}

        for num in nums:
            nums_count[num] = nums_count.get(num, 0) + 1
        
        nums_list = []

        for key, val in nums_count.items():
            nums_list.append([val, key])
        
        nums_list.sort(reverse=True)

        ans = []

        for i in range(k):
            ans.append(nums_list[i][1])
        
        return ans