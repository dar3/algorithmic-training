def solution(A):

    sorted_list = sorted(A)
    left = 0
    right = len(A)-1
    min_abs_sum = abs(sorted_list[left] + sorted_list[right])

    while left <= right:
        current_sum = sorted_list[left] + sorted_list[right]
        min_abs_sum = min(min_abs_sum, abs(current_sum))
        if current_sum < 0:
            left += 1
        elif current_sum > 0:
            right -= 1
        elif current_sum == 0:
            return 0
    print(min_abs_sum)
    return min_abs_sum

solution([1,4,-3])
solution([-8,4,5,-10,3])