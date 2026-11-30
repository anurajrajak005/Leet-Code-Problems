from typing import List


class Solution:

  def minCost(self, nums: List[int]) -> int:
    n = len(nums)
    mid = sorted(nums[1 : n - 1])

    total_cost = nums[0] + nums[-1]

    for i in range(0, len(mid) - 1, 2):
      pair_sum = mid[i] + mid[i + 1]
      if pair_sum < 0:
        total_cost += pair_sum
      else:
        break

    return total_cost
