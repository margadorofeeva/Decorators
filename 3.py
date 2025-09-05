import datetime
import functools

def logger(path):
    def __logger(old_function):
        @functools.wraps(old_function)
        def new_function(*args, **kwargs):
            result = list(old_function(*args, **kwargs))
            with open(path, "a", encoding="utf-8") as f:
                f.write(
                    f"{datetime.datetime.now()} | "
                    f"Функция: {old_function.__name__} | "
                    f"Аргументы: {args}, {kwargs} | "
                    f"Результат: {result}\n"
                )
            return result
        return new_function
    return __logger

@logger("flat_generator.log")
def flat_generator(list_of_lists):
    for sublist in list_of_lists:
        for item in sublist:
            yield item

nested_list = [
    ['a', 'b', 'c'],
    ['d', 'e', 'f', 'h', False],
    [1, 2, None]
]

flat_list = flat_generator(nested_list)
print(flat_list)