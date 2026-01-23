# exp1 to write any code and then upload to github(push and commit)
# Bubble Sort Algorithm in Python

def bubble_sort(arr):
    n = len(arr)
    
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                # Swap
                arr[j], arr[j+1] = arr[j+1], arr[j]
    
    return arr

# Driver code
numbers = [64, 34, 25, 12, 22, 11, 90]

print("Original List:", numbers)
sorted_numbers = bubble_sort(numbers)
print("Sorted List:", sorted_numbers)
