def linear_search(arr, target):
    iterations = 0
    for i in range (len(arr)):
        iterations+=1
        print(f"Iteration {iterations}: Checking arr[{i}] = {arr[i]}")
        if arr [i]==target:
            print(f"-->  Found {target} at index {i} in {iterations} Iteration(s)\n")
            return i
    print(f"--> {target} not found after {iterations} Iteration(s)")
    return -1
data = [47,42,23,25,54,29,74] 
print("Array:", data)
best_target = 47
best_index = linear_search(data, best_target)       
print(f"Best case -> searching {best_target}: found at index {best_index}")

avg_target = 25
avg_index = linear_search(data, avg_target)       
print(f"Average case -> searching {avg_target}: found at index {avg_index}")

worst_target = 74
worst_index = linear_search(data, worst_target)       
print(f"Worst case -> searching {worst_target}: found at index {worst_index}")

missing_target = 100
missing_index = linear_search(data, missing_target)       
print(f"Worst case -> (not found) searching {missing_target}: result {missing_index}")