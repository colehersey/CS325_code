from typing import List

def feedDog(hunger_level: List[int], biscuit_size: List[int]) -> int:
    """
    return max num of dogs that can be satisfied by the biscuits
    a dog with hunger h can be satisfied by a biscuit of size b >= h.
    each dog gets at most one biscuit; each biscuit used at most once.
    """
    if not hunger_level or not biscuit_size:
        return 0

    hunger_level.sort()
    biscuit_size.sort()

    i = 0  # index into hunger_level (dogs)
    j = 0  # index into biscuit_size (biscuits)
    satisfied = 0

    while i < len(hunger_level) and j < len(biscuit_size):
        if biscuit_size[j] >= hunger_level[i]:
            satisfied += 1
            i += 1
            j += 1
        else:
            # biscuit too small; try a bigger biscuit
            j += 1

    return satisfied