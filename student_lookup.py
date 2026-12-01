"""
Fast Student Record Lookup System
Course: COMP 3305 Analysis of Algorithms
Presented by: Alex Hall, Brandon Clark
Description:
    Uses Divide-and-Conquer Merge Sort (O(n log n)) to organize unsorted
    student tuples (Student ID, Student Name, Grade) and Binary Search
    (O(log n)) to retrieve any student's grade in logarithmic steps.
"""


# 1. MERGE SORT — O(n log n)
def merge_sort(students):
    if len(students) <= 1:
        return students

    mid = len(students) // 2
    left_half = merge_sort(students[:mid])
    right_half = merge_sort(students[mid:])

    return merge(left_half, right_half)


def merge(left, right):
    sorted_list = []
    i = j = 0

    # Compare only index 0 (Student ID) while keeping the full tuple together
    while i < len(left) and j < len(right):
        if left[i][0] < right[j][0]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    # Append any remaining student tuples
    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])
    return sorted_list


# 2. BINARY SEARCH — O(log n)
def binary_search(sorted_students, target_id):
    low = 0
    high = len(sorted_students) - 1

    while low <= high:
        mid = (low + high) // 2
        current_id = sorted_students[mid][0]

        if current_id == target_id:
            return sorted_students[mid]
        elif current_id < target_id:
            low = mid + 1
        else:
            high = mid - 1

    return None


# 3. SAMPLE EXECUTION
if __name__ == "__main__":
    # Each student is stored as (Student ID, Student Name, Grade)
    unsorted_records = [
        (1042, "Jordan", 88),
        (1015, "Taylor", 94),
        (1089, "Alex", 91),
        (1003, "Morgan", 79),
        (1056, "Casey", 85),
    ]

    print("Original Unsorted Records:")
    for record in unsorted_records:
        print(" ", record)

    # Step 1: Sort records ascending by Student ID
    sorted_records = merge_sort(unsorted_records)
    print("\nSorted Records (by ID):")
    for record in sorted_records:
        print(" ", record)

    # Step 2: Search for target Student ID 1042
    target = 1042
    print(f"\nSearching for Student ID {target}...")
    result = binary_search(sorted_records, target)

    if result:
        print(f"Found: ID={result[0]}, Name={result[1]}, Grade={result[2]}")
    else:
        print(f"Student ID {target} not found.")
