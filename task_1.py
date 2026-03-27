def count_local_variables(func):
    return func.__code__.co_nlocals

def my_test_function(a, b):
    x = 10
    y = 20
    name = "Python"
    result = a + b + x + y
    return result

num_vars = count_local_variables(my_test_function)
print(f"Кількість локальних змінних у функції '{my_test_function.__name__}': {num_vars}")

print(f"Назви змінних: {my_test_function.__code__.co_varnames}")