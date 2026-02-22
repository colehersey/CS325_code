from typing import List

def amount(nums_list: List[int], target_sum: int) -> List[List[int]]:
    """
    - Return all unique combinations that sum to target_sum.
    - Each element from nums_list can be used once per combination
    - Exclude duplicate combinations (e.g. [1,2] and [2,1] are the same)
    """
    #sort the list to allow for early termination and duplicate skipping
    nums_list.sort()
    #same logic as powerset, this will store all of the valid combinations found
    result: List[List[int]] = []
    #this will store the current combination that is being tested
    combo: List[int] = []

    def backtrack(start: int, remaining: int) -> None:
        #Base Case 1: if remaining is 0, we found a valid combination
        if remaining == 0:
            result.append(combo.copy())
            return
        #Base Case 2: if remaining is negative, this branch will never work so end early
        if remaining < 0:
            return

        prev = None  # used to skip duplicates at this depth
        #try each possible element beginning from the 'start' index
        for i in range(start, len(nums_list)):
            x = nums_list[i]

            # skip same-value choices at the same depth (prevents duplicates)
            if prev is not None and x == prev:
                continue

            # since sorted, no need to continue if x is too large
            if x > remaining:
                break
            #record this value as "used" for duplicate skipping
            prev = x
            #add current value to the current combination 
            combo.append(x)
            #move to the next index and reduce the remaining sum by x
            backtrack(i + 1, remaining - x)   # i+1 => each occurrence used at most once
            #remove the last chosen element to try the next possibility
            combo.pop()

    #inital call to backtrack with starting index 0 and the full target sum
    backtrack(0, target_sum)
    return result