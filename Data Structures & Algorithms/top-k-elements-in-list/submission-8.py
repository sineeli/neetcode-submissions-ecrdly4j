class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_count = {}
        max_val = -1

        for num in nums:
            nums_count[num] = nums_count.get(num, 0) + 1
            max_val = max(nums_count[num], max_val)
        
        count_list = [[] for i in range(max_val + 1)]

        for key, val in nums_count.items():
            count_list[val].append(key)
        
        print(count_list) # 0 -> []
        # 1- > [1]
        # 2 -> [2]
        # 3 -> [3]
        ans = [] # ans ->[3] ,[3, 2]
        for i in range(max_val, 0, -1):
            if count_list[i]:
                ans.extend(count_list[i])
            if len(ans) >= k:
                break
            
        return ans