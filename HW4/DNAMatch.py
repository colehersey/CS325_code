def dna_match_topdown(DNA1, DNA2):
    """
    Top-down DP (memoization) for Longest Common Subsequence (LCS) length.
    Subsequence = not necessarily continuous (can skip characters).
    """
    n, m = len(DNA1), len(DNA2)
    memo = {}

    def helper(i, j):
        # no matches possible if we reach the end of either string
        if i == n or j == m:
            return 0

        if (i, j) in memo:
            return memo[(i, j)]

        if DNA1[i] == DNA2[j]:
            # if chars match, we can include this char in LCS
            ans = 1 + helper(i + 1, j + 1)
        else:
            # if chars don't match, we can skip one char from either string
            # and take the best result.
            ans = max(helper(i + 1, j), helper(i, j + 1))

        memo[(i, j)] = ans
        return ans

    return helper(0, 0)


def dna_match_bottomup(DNA1, DNA2):
    """
    Bottom-up DP for Longest Common Subsequence (LCS) length.

    dp[i][j] = LCS length of DNA1[:i] and DNA2[:j]
    Answer is dp[n][m].
    """
    n, m = len(DNA1), len(DNA2)

    # dp has (n+1) x (m+1) so dp[0][*] and dp[*][0] represent empty prefixes
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    # build up from small prefixes to larger prefixes
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if DNA1[i - 1] == DNA2[j - 1]:
                # Match: extend the best subsequence from the previous prefixes
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                # Mismatch: best is skipping one char from either prefix
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[n][m]