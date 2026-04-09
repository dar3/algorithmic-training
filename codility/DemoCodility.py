def solution(A):
    # We create (set) from elements of A list.
    # Searching in set has avg complexity O(1),

    present_numbers = set(A)

    # we start from smallest positive integer number
    smallest_missing = 1


    # check every number till we find number which is not in the set
    while smallest_missing in present_numbers:
        smallest_missing += 1

    print(smallest_missing)
    return smallest_missing


list1 = [1,3,6,4,1,2]
list2 = [1,2,3]
list3 = [-1,-3]

solution(list1)
solution(list2)
solution(list3)