def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        swapped = False

        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


def main():
    numbers = [5, 3, 8, 2, 1, 4]

    print("Original list:", numbers)

    sorted_numbers = bubble_sort(numbers.copy())

    print("Sorted list:", sorted_numbers)


if __name__ == "__main__":
    main()