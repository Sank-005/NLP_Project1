def max_partitions(nums):
    n = len(nums)
    
    left, right = {}, {}
    presum = [0] * n
    postsum = [0] * n
    presum[0] = nums[0]
    
    for i in range(1, n):
        presum[i] = presum[i - 1] + nums[i]
    
    postsum[n - 1] = nums[n - 1]
    for i in range(n - 2, -1, -1):
        postsum[i] = postsum[i + 1] + nums[i]
    
    mp = {}
    mp[0] = 1
    ans = 0
    
    # from left to right
    leftsum = 0
    for i in range(n):
        if i != 0 and i != n - 1:
            element_to_remove = postsum[i] - leftsum
            if element_to_remove in mp:
                ans += 1
        leftsum += nums[i]
        if nums[i] in mp:
            mp[nums[i]] += 1
        else:
            mp[nums[i]] = 1
    
    mp.clear()
    
    # from right to left
    rightsum = 0
    for i in range(n - 1, -1, -1):
        if i != 0 and i != n - 1:
            element_to_remove = presum[i] - rightsum
            if element_to_remove in mp:
                ans += 1
        rightsum += nums[i]
        if nums[i] in mp:
            mp[nums[i]] += 1
        else:
            mp[nums[i]] = 1
    
    return ans

# Example usage
t = int(input())
results = []
for _ in range(t):
    # n = int(input())
    arr = list(map(int, input().split()))
    ans = max_partitions(arr)
    results.append(ans)
# print(maximize_partitions(n, arr))  # Output will vary based on the input array
print("Ans:\n", *results)