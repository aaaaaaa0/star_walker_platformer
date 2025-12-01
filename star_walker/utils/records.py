arr = []

def quick_sort(arr, low, high):
    if low >= high:
        return
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] >= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    pi = i + 1
    quick_sort(arr, low, pi - 1)
    quick_sort(arr, pi + 1, high)

def save_score(score):
    global arr
    arr.append(score)
    if len(arr) > 1:
        quick_sort(arr, 0, len(arr) - 1)
    arr = arr[:5]

def get_high_score():
    return arr[0] if arr else 0