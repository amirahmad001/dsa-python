class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        t_sum = 0
        for num in nums:
            t_sum += num
        l_sum = 0
        for i in range(len(nums)):
            if t_sum - l_sum - nums[i] == l_sum :
                return i
            else:
                l_sum += nums[i]
        return -1

#class Solution:
#     def pivotIndex(self, nums: List[int]) -> int:
#         for i in range(len(nums)):
#             #find left
#             l_sum = 0
#             for l in range(i):
#                 l_sum += nums[l]
            
#             #find right sum
#             r_sum = 0
#             for r in range(i+1,len(nums)):
#                 r_sum += nums[r]
            
#             if l_sum == r_sum:
#                 return i
#         return -1
        
