def compare_search_algorithms(arr, target):
    output = ["Search Comparison Report"]
    
    # Linear Search
    linear_comparisons = 0
    linear_index = -1
    for i in range(len(arr)):
        linear_comparisons += 1
        if arr[i] == target:
            linear_index = i
            break
            
    output.append(f"Linear Search: Index {linear_index}, Comparisons {linear_comparisons}")
    
    # Binary Search
    binary_comparisons = 0
    binary_index = -1
    left, right = 0, len(arr) - 1
    
    while left <= right:
        binary_comparisons += 1
        mid = (left + right) // 2
        
        if arr[mid] == target:
            binary_index = mid
            # Continue searching on the left to find the first occurrence
            right = mid - 1
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
            
    output.append(f"Binary Search: Index {binary_index}, Comparisons {binary_comparisons}")
    
    # Comparison
    if linear_comparisons < binary_comparisons:
        output.append("Linear Search is better")
    elif binary_comparisons < linear_comparisons:
        output.append("Binary Search is better")
    else:
        output.append("Both Equal")
        
    return output