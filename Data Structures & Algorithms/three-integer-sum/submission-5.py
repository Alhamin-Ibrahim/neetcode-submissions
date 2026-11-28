class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        seen = set()
        res = []
        for i in range(len(nums) - 2):
            l, r = i + 1, len(nums) - 1
            while l < r:
                if (nums[i] + nums[l] + nums[r]) == 0:
                    triplet = (nums[i], nums[l], nums[r])
                    if triplet not in seen:
                        res.append([nums[i], nums[l], nums[r]])
                        seen.add(triplet)
                    l += 1
                    r -= 1
                elif (nums[i] + nums[l] + nums[r]) >= 0:
                    r -= 1
                else:
                    l += 1
        
        return res