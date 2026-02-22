from typing import List

def powerset(input_set: List[int]) -> List[List[int]]:
    """
    Return the power set of input_set (all subset of input_set including the empty set and input_set itself)
    """
    result: List[List[int]] = []
    subset: List[int] = []

    def backtrack(i: int) -> None:
        # decision done for all elements
        if i == len(input_set):
            result.append(subset.copy())
            return

        # include input_set[i]
        subset.append(input_set[i])
        backtrack(i + 1)

        # exclude input_set[i]
        subset.pop()
        backtrack(i + 1)

    backtrack(0)
    return result