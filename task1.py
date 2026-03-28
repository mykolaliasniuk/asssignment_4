def evaluate_polynomial(poly_dict, x):
    result = 0
    for key, value in poly_dict.items():
        result += value*(x**key)
    return result

my_poly = {0: -10, 2: 3, 4: 1}
result1 = evaluate_polynomial(my_poly, 2)
result2 = evaluate_polynomial(my_poly, -1.5)
result3 = evaluate_polynomial(my_poly, 9)
print(result1)
print(result2)
print(result3)