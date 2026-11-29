def reverse_in_place(chars: list[str]) -> None:
  left, right = 0, len(chars) - 1
  while left < right:
    chars[left], chars[right] = chars[right], chars[left]
    left += 1
    right -= 1
