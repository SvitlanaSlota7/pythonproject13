def outer_function(greeting):

    def inner_function(name):
        return f"{greeting}, {name}!"

    return inner_function

hello_func = outer_function("Привіт")
welcome_func = outer_function("Ласкаво прошу")

print(hello_func("Олександре"))
print(welcome_func("Маріє"))  