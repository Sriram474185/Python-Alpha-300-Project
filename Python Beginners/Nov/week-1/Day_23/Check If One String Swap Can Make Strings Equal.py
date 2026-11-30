def areAlmostEqual(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False
    diff_indices = []
    for i in range(len(s1)):
        if s1[i] != s2[i]:
            diff_indices.append(i)
            if len(diff_indices) > 2:
                return False
    if len(diff_indices) == 0:
        return True
    if len(diff_indices) == 2:
        first = diff_indices[0]
        second = diff_indices[1]
        if s1[first] == s2[second] and s1[second] == s2[first]:
            return True

    return False
