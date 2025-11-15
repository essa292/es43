def tuple_product(numbers):
    product = 1
    for num in numbers:
        product *= num
    return product

# Example tuple
my_tuple = (4, 2, 3, 4, 5, 8)
result = tuple_product(my_tuple)

print("Tuple:", my_tuple)
print("Product:", result)
