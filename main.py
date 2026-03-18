def largestElement(arr, n):
    max = arr[0]
    for i in range(1, n):
        if arr[i] > max:
            max = arr[i]
    return max
if __name__=="__main__":
    arr1 = [2, 5, 7, 1, 0]
    n=len(arr1)
    max = largestElement(arr1, n)
    print(f"the largest number is:{max}")
