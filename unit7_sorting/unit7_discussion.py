"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # create a copy of the list so the original is not modified
    sorted_lst = lst.copy()
    n = len(sorted_lst)

    # outer loop to track number of passes made through the list
    for i in range(n - 1):
        # swapped variable set to false each pass of the outer loop
        swapped = False

        # inner loop compares adjacent elements up to the unsorted portion
        for j in range(n - i - 1):
            # compare adjacent elements
            if sorted_lst[j] > sorted_lst[j + 1]:
                temp = sorted_lst[j]                # save current list item
                sorted_lst[j] = sorted_lst[j + 1]   # swap next item into current position
                sorted_lst[j + 1] = temp            # place item that was the current item into next position
                swapped = True                      # indicate that a swap occurred

        # if swap is false then break out of the outer loop because the list is sorted
        if not swapped:
            break

    return sorted_lst


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # a list with 1 or fewer elements is already sorted, stop splitting
    if len(lst) <= 1:
        return lst[:]

    # divide list into two halves
    mid = len(lst) // 2
    left_half = lst[:mid]
    right_half = lst[mid:]

    # sort each half with recursion
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    # use the merge function to merge the two sorted halves and return the list
    return merge(left_sorted, right_sorted)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    # result list and left and right position markers
    result = []
    left_pos = 0
    right_pos = 0

    # compare values from the left and right lists and repeatedly take the smaller front value
    # until one list runs out
    while left_pos < len(left) and right_pos < len(right):
        if left[left_pos] <= right[right_pos]:
            result.append(left[left_pos])
            left_pos += 1
        else:
            result.append(right[right_pos])
            right_pos += 1

    # take the items of the left list, starting from the current left index to the end, and add that
    # portion to the result list
    result.extend(left[left_pos:])
    # same for the right list
    result.extend(right[right_pos:])

    return result

def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")

    # new unsorted list
    list_1 = [4, 3, 8, 2, 9, 6, 1, 0, 7, 5]

    # show the original list
    print(f"Unsorted list:\n{list_1}\n")

    # show the bubble sorted list
    print(f"Bubble sorted list:\n{bubble_sort(list_1)}\n")

    # merge sort on the same list
    print(f"Merge sorted list:\n{merge_sort(list_1)}\n")


    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")

    # new list
    list_2 = [87, 64, 79, 59, 70, 11, 33, 67, 65, 19, 10, 42]

    # show the original list
    print(f"Unsorted list:\n{list_2}\n")

    # show the bubble sorted list
    print(f"Bubble sorted list:\n{bubble_sort(list_2)}\n")

    # merge sort on the same list
    print(f"Merge sorted list:\n{merge_sort(list_2)}\n")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # list with duplicates
    edge_case_list_1 = [42, 87, 19, 42, 65, 93, 19, 28, 74, 65, 51, 14]

    # show the original list
    print(f"Unsorted list with duplicate values:\n{edge_case_list_1}\n")

    # show the bubble sorted list
    print(f"Bubble sorted list with duplicate values:\n{bubble_sort(edge_case_list_1)}\n")

    # merge sort on the same list
    print(f"Merge sorted list with duplicate values:\n{merge_sort(edge_case_list_1)}\n")

    # reverse-sorted list
    edge_case_list_2 = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]

    # show the original list
    print(f"Reverse-sorted list:\n{edge_case_list_2}\n")

    # show the bubble sorted list
    print(f"Bubble sorted list that started in reverse order:\n{bubble_sort(edge_case_list_2)}\n")

    # merge sort on the same list
    print(f"Merge sorted list that started in reverse order:\n{merge_sort(edge_case_list_2)}\n")

if __name__ == "__main__":
    main()