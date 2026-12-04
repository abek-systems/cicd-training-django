def course_total(seats, price):
    if type(seats) is not int or not 1 <= seats <= 100:
        raise ValueError('Choose 1–100 seats.')
    if type(price) is not int or price < 0:
        raise ValueError('Price must be a non-negative integer.')
    return seats * price
