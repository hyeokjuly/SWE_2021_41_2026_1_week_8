from typing import List

def twoSum(nums: List[int], target: int) -> List[int]:
  # YOUR ANSWER
  # there's only 1 possible solution, so return as soon as we find it
  for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
      if nums[i] + nums[j] == target:
        return [i, j]
  return

nums = [3,3]
target = 6
print(twoSum(nums, target))