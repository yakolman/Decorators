from my_iter import FlatIterator
from Decorator import logger

#Проверка работоспособности итератора:
@logger
def Myiter():
    z = FlatIterator([
            ['a', 'b', 'c'],
            ['d', 'e', 'f', 'h', False],
            [1, 2, None]
    ])
    result = [x for x in z]
    return result
Myiter()