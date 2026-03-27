def choose_func(nums: list, func1, func2):
    if all(num > 0 for num in nums):
        return func1(nums)
    else:
        return func2(nums)

def square_nums(nums):

    return list(map(lambda x: x ** 2, nums))

def remove_negatives(nums):
    # filter залишає лише ті елементи, де умова True
    return list(filter(lambda x: x > 0, nums))

nums_all_positive = [1, 2, 3, 4, 5]
nums_with_negatives = [1, -2, 3, -4, 5]

# Тест 1: Всі числа позитивні -має спрацювати square_nums
result1 = choose_func(nums_all_positive, square_nums, remove_negatives)
print(f"Тест 1 (позитивні): {nums_all_positive} => {result1}")

# Тест 2: Є від'ємні числа - має спрацювати remove_negatives
result2 = choose_func(nums_with_negatives, square_nums, remove_negatives)
print(f"Тест 2 (з від'ємними): {nums_with_negatives} => {result2}")

# Перевірка через assert
assert result1 == [1, 4, 9, 16, 25]
assert result2 == [1, 3, 5]
print("\nПеревірки пройдено")