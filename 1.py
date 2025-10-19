from collections import deque

def maxSlidingWindow(nums: list[int], k: int) -> list[int]:
    # dq will store indices, and the values at these indices are strictly decreasing
    dq = deque()
    result = []
    
    for i in range(len(nums)):
        # 1. CLEAN UP (LEFT POP): Remove indices that are out of the window
        # An index is out of the window if it's k positions behind the current index i.
        if dq and dq[0] == i - k:
            dq.popleft()
            
        # 2. MAINTAIN MONOTONICITY (RIGHT POP): Remove indices whose corresponding 
        # elements are less than or equal to the current element (nums[i]).
        # The new element nums[i] is greater/equal and comes later, making the old 
        # smaller/equal elements useless as they'll never be the maximum.
        while dq and nums[dq[-1]] <= nums[i]:
            dq.pop()
            
        # 3. ADD CURRENT INDEX: Add the current index i to the deque.
        dq.append(i)
        
        # 4. RECORD MAXIMUM: Once the window is fully formed (i >= k - 1), 
        # the max element is always at the index at the front of the deque (dq[0]).
        if i >= k - 1:
            result.append(nums[dq[0]])
            
    return result

# Example provided in the image:
nums = [1, 3, -1, -3, 5, 6, 7]
k = 3
output = maxSlidingWindow(nums, k)

print(f"Input: nums = {nums}, k = {k}")
print(f"Output: {output}") 
# Output: [3, 3, 5, 6, 7]