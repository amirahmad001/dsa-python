class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = [[] for i in range(len(nums)+1)]
        hm = {}
        for num in nums:
            if num in hm:
                hm[num] += 1
            else:
                hm[num] = 1
        # print(count)
        # print(hm)
        for key in hm:
            # print(count[hm[key]])
            count[hm[key]].append(key)
        #print(count)
        ans = []
        for i in range(len(count)-1,-1,-1):
            if len(count[i]) != 0 and len(count[i]) <= k:
                ans.extend(count[i])
                k = k - len(count[i])
            elif len(count[i]) > k:
                ans.extend(count[i][:k])
                k = 0
            if k == 0:
                break
        return ans

  # class Solution:
  #   def topKFrequent(self, nums: List[int], k: int) -> List[int]:
  #       hmap = {}
  #       for num in nums:
  #           if num in hmap:
  #               hmap[num] += 1
  #           else:
  #               hmap[num] = 1
  #       s_hmap = dict(sorted(hmap.items(),key = lambda x : x[1],reverse = True))
  #       #print(type(s_hmap),s_hmap.keys())
  #       return list(s_hmap.keys())[:k]
        
