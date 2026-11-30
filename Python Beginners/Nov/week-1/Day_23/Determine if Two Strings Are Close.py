def closeStrings(word1: str, word2: str) -> bool:
    if len(word1) != len(word2):
        return False
    freq1 = [0] * 26
    freq2 = [0] * 26

    for ch in word1:
        idx = ord(ch) - ord('a')
        freq1[idx] += 1

    for ch in word2:
        idx = ord(ch) - ord('a')
        freq2[idx] += 1

    for i in range(26):
        has_char_1 = freq1[i] > 0
        has_char_2 = freq2[i] > 0
        if has_char_1 != has_char_2:
            return False
    freq1.sort()
    freq2.sort()

    for i in range(26):
        if freq1[i] != freq2[i]:
            return False

    return True
