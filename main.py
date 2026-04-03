# import ast
# import operator
#
# ALLOWED_OPERATORS = {
#     ast.Add: operator.add,
#     ast.Sub: operator.sub,
#     ast.Mult: operator.mul,
#     ast.Div: operator.truediv,
#     ast.Pow: operator.pow,
# }
#
# def safe_eval(node):
#     if isinstance(node, ast.BinOp):
#         left = safe_eval(node.left)
#         right = safe_eval(node.right)
#         op = type(node.op)
#
#         if op in ALLOWED_OPERATORS:
#             return ALLOWED_OPERATORS[op](left, right)
#         else:
#             raise ValueError("Недозволена операція")
#
#     elif isinstance(node, ast.Num):
#         return node.n
#
#     elif isinstance(node, ast.UnaryOp):
#         return -safe_eval(node.operand)
#
#     else:
#         raise ValueError("Некоректний вираз")
#
#
# # ---------------- ДЕКОРАТОР ----------------
# def checker(*exc_types):
#     def decorator(func):
#         def wrapper(*args, **kwargs):
#             try:
#                 result = func(*args, **kwargs)
#             except exc_types as e:
#                 print(f"❌ Помилка: {e}")
#             else:
#                 print(f"✅ Результат: {result}")
#                 return result
#         return wrapper
#     return decorator
#
#
# # ---------------- ЗАМИКАННЯ (ІСТОРІЯ) ----------------
# def history_storage():
#     history = []
#
#     def add_record(expression, result):
#         history.append((expression, result))
#
#     def get_history():
#         return history
#
#     return add_record, get_history
#
#
# add_record, get_history = history_storage()
#
#
# # ---------------- КАЛЬКУЛЯТОР ----------------
# @checker(ValueError, TypeError, SyntaxError, ZeroDivisionError)
# def calculate(expression):
#     tree = ast.parse(expression, mode='eval')
#     result = safe_eval(tree.body)
#
#     add_record(expression, result)
#     return result
#
#
# # ---------------- ГЕНЕРАТОР ----------------
# def raise_to_the_degrees(number, max_degree):
#     for i in range(max_degree):
#         yield number ** i
#
#
# # ---------------- ВИКОРИСТАННЯ ----------------
# calculate("2 + 3 * 4")
# calculate("10 / 0")        # помилка
# calculate("2 ** 5")
#
# print("\n📜 Історія:")
# for expr, res in get_history():
#     print(f"{expr} = {res}")
#
#
# print("\n⚡ Генератор степенів:")
# gen = raise_to_the_degrees(2, 5)
# for value in gen:
#     print(value)





# def checker(*exc_types):
#     def decorator(function):
#         def wrapper(*args, **kwargs):
#             try:
#                 result = function(*args, **kwargs)
#             except exc_types as exc:
#                 print(f"[ERROR] Problem: {type(exc).__name__} -> {exc}")
#                 return None
#             except Exception as exc:
#                 print(f"[CRITICAL] Unexpected error: {type(exc).__name__} -> {exc}")
#                 return None
#             else:
#                 print(f"[OK] Result: {result}")
#                 return result
#         return wrapper
#     return decorator
#
#
# @checker(NameError, TypeError, SyntaxError, ZeroDivisionError)
# def calculate(expression):
#     return eval(expression)






my_list = [1, 2, 3]
iterator = iter(my_list)
print(iterator)
print(next(iterator))
print(next(iterator))
print(next(iterator))
# print(next(iterator))


my_list = [1, 2, 3]
iterator = iter(my_list)
for elem in iterator:
    print(elem)


def raise_to_the_degrees(number, max_degree):
    i=0
    for _ in range(max_degree):
        yield number**i
        i+=1



# res = raise_to_the_degrees(122345, 500)
# print(res)
# for _ in res:
#     print(_)



def create_message():
    text = 'Hello'

def outer():
    x = 10
    def inner():
        return x
    return inner()

fn = outer()

print(fn)


def checker(*exc_types):
    def checker(function):
        def checker(*args, **kwargs):
            try:
                result = function(*args, **kwargs)
            except (exc_types) as exc:
                print(f"We have problems {exc}")
            else:
                print(f"No problems. Result - {result}")
        return checker
    return checker

@checker(NameError, TypeError, SyntaxError)
def calculate(expression):
    return eval(expression)
calculate("2+2")
