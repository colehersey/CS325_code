def evaluateString(s: str) -> int:
    """
    Evaluates a string expression containing integers and '+' operators.
    
    Args:
        s: String expression like "1+2+3"
    
    Returns:
        Integer result
    """
    s = s.strip()
    
    # scan string for the addition operator
    for i, ch in enumerate(s):
        if ch == '+':
            # recuresively evaluate integers on both sides of '+'
            return evaluateString(s[:i]) + evaluateString(s[i+1:])
    
    # no + found, convert to integer
    return int(s)