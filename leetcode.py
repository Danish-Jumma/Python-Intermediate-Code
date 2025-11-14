# Example 1:

# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]
# Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].

nums = [10, 12, 16, 18]
target = 28

length = len(nums)

for i in range(length):
    for j in range(i + 1, length): 
        if nums[i] + nums[j] == target:
            print([i, j])  
