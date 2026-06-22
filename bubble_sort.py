def bubble_sort(arr):
    """
    Sorts an array using the Bubble Sort algorithm.
    
    Args:
        arr (list): A list of comparable elements to be sorted.
        
    Returns:
        list: The sorted list in ascending order.
        
    Time Complexity: O(n^2) - Worst and average case
    Space Complexity: O(1) - Sorts in place
    """
    n = len(arr)
    
    # Traverse through all array elements
    for i in range(n):
        # Flag to optimize: if no swaps occur, array is already sorted
        swapped = False
        
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            # Swap if the element found is greater than the next element
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        # If no swaps occurred, array is sorted
        if not swapped:
            break
    
    return arr


# Example usage and test cases
if __name__ == "__main__":
    # Test case 1: Unsorted array
    test1 = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original array: {test1}")
    print(f"Sorted array: {bubble_sort(test1)}")
    print()
    
    # Test case 2: Already sorted array
    test2 = [1, 2, 3, 4, 5]
    print(f"Already sorted: {test2}")
    print(f"Result: {bubble_sort(test2)}")
    print()
    
    # Test case 3: Reverse sorted array
    test3 = [5, 4, 3, 2, 1]
    print(f"Reverse sorted: {test3}")
    print(f"Result: {bubble_sort(test3)}")
    print()
    
    # Test case 4: Single element
    test4 = [42]
    print(f"Single element: {test4}")
    print(f"Result: {bubble_sort(test4)}")
