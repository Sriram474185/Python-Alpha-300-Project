def minOperations(s: str) -> int:
    start_with_zero_flips = 0
    start_with_one_flips = 0
    for i in range(len(s)):
        ch = s[i]
        expected_zero_pattern = '0' if i % 2 == 0 else '1'
        if ch != expected_zero_pattern:
            start_with_zero_flips += 1
        expected_one_pattern = '1' if i % 2 == 0 else '0'
        if ch != expected_one_pattern:
            start_with_one_flips += 1
    if start_with_zero_flips < start_with_one_flips:
        return start_with_zero_flips
    return start_with_one_flips
