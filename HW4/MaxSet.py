def max_independent_set(nums):
    """
    Returns a subsequence of non-consecutive numbers with maximum sum.
    If all numbers are negative, return [].

    "House robber" leetcode-style problem.
    """

    if not nums:
        return []

    n = len(nums)

    # dp[i] = best (maximum) sum achievable using nums[0..i] with no adjacent picks
    dp = [0] * n

    # choose[i] = True means: in the optimal construction for dp[i],
    # we decide to INCLUDE nums[i].
    # we use this to reconstruct the actual subsequence at the end.
    choose = [False] * n

    # Base case for i = 0:
    # If nums[0] is negative, better to take nothing -> dp[0] = 0
    dp[0] = max(0, nums[0])
    if nums[0] > 0:
        choose[0] = True

    if n > 1:
        # for i = 1, either take best from i=0 or take nums[1] alone
        dp[1] = max(dp[0], nums[1])

        # choose[1] is True only if taking nums[1] beats dp[0]
        choose[1] = nums[1] > dp[0]

    # fill dp table for i >= 2
    for i in range(2, n):
        # Option 1: skip nums[i] -> dp[i-1]
        skip = dp[i - 1]

        # Option 2: take nums[i] -> dp[i-2] + nums[i] (must skip adjacent)
        take = dp[i - 2] + nums[i]

        # pick the better option and record decision for reconstruction
        if skip > take:
            dp[i] = skip
            # choose[i] stays False (meaning: we did not take nums[i])
        else:
            dp[i] = take
            choose[i] = True

    # if maximum sum is 0, returning [] is allowed by the spec.
    if dp[n - 1] <= 0:
        return []

    # reconstruct chosen elements by walking backward.
    # if choose[i] is True, we included nums[i], so next valid index is i-2.
    result = []
    i = n - 1
    while i >= 0:
        if choose[i]:
            result.append(nums[i])
            i -= 2
        else:
            i -= 1

    #built the answer backwards, so reverse it.
    result.reverse()
    return result