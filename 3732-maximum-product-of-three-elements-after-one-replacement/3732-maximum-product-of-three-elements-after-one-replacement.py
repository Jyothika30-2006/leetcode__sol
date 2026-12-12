
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()

        n = len(nums)

        a = abs(nums[0] * nums[1])
        b = abs(nums[-1] * nums[-2])
        c = abs(nums[0] * nums[-1])

        return 100000 * max(a, b, c)
