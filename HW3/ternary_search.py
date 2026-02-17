def ternary_search(input_list, target):
    """
    Perform a ternary search on a sorted list to find the index of the target value.

    :param input_list: A list of sorted elements.
    :param target: The value to search for in the list.
    :return: The index of the target if found, otherwise None
    """
    left, right = 0, len(input_list) - 1

    #continur searching while a valid interval exists
    while left <= right:
        #Divide: split the list into three parts
        third_length = (right - left) // 3
        mid1 = left + third_length
        mid2 = right - third_length

        #Conquer: check which part may contain the target
        if input_list[mid1] == target:
            return mid1 + 1  #must be 1-based index
        if input_list[mid2] == target:
            return mid2 + 1 #must be 1-based index

        #Use sorted order to determine which third to search
        if target < input_list[mid1]:
            #target has to be in the left third
            right = mid1 - 1
        elif target > input_list[mid2]:
            #target has to be in the right third
            left = mid2 + 1
        #target is in the middle third
        else:
            left = mid1 + 1
            right = mid2 - 1
    #interval invalid, target not found
    return None 