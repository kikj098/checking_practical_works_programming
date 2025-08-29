def choice_menu(items, input_msg):
    """ Выбор пункта или нескольких из списка по номеру """
    length = len(items)
    print('0) Выбрать всё')
    for i in range(length):
        print(f'{i + 1}) {items[i]}')
    indexes = [int(n) - 1 for n in input(input_msg).split()]
    if indexes == [-1]:
        indexes = list(range(length))
    return [item for i, item in enumerate(items) if i in indexes]
