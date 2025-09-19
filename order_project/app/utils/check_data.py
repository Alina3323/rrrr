def check_total_cost(input_data: int) -> int:
    """
    Функция считает общую стоимость заказа скрепок.
    :param input_data: количество скрепок
    :return: общая стоимость
    """
    if input_data <= 0:
        raise ValueError("Кол-во должно быть больше 0")

    if 1 <= input_data <= 100:
        price = 10
    elif 101 <= input_data <= 200:
        price = 9
    elif 201 <= input_data <= 300:
        price = 8
    else:
        price = 7

    return input_data * price