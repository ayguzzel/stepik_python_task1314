
purchases = [
    {"item": "apple", "category": "fruit", "price": 1.2, "quantity": 10},
    {"item": "banana", "category": "fruit", "price": 0.5, "quantity": 5},
    {"item": "milk", "category": "dairy", "price": 1.5, "quantity": 2},
    {"item": "bread", "category": "bakery", "price": 2.0, "quantity": 3},
]


def total_revenue(purchases):
    revenue = 0
    for i in purchases:
        revenue+=i["price"]*i["quantity"]
    return revenue


def items_by_category(purchases):
    d=dict()
    for i in purchases:
        key=i["category"]
        value = []
        for k in purchases:
            if k["category"] == key:
                value.append(k["item"])
        d[key]=value
    return d


def expensive_purchases(purchases, min_price):
    exp_list=[]
    for i in purchases:
        if i["price"] >= min_price:
            exp_list.append(i)
    return exp_list

def average_price_by_category(purchases):
    import math
    d=dict()
    for i in purchases:
        key=i["category"]
        value = []
        for k in purchases:
            if k["category"] == key:
                value.append(k["price"])
        d[key]=value
    for cat in d:
        avg_price=sum(d[cat])/len(d[cat])
        d[cat]=avg_price
    return d

def most_frequent_category(purchases):
    d=dict()
    for i in purchases:
        key=i["category"]
        sum_quantity=0
        for k in purchases:
            if k["category"] == key:
                sum_quantity+=k["quantity"]
        d[key]=sum_quantity
    max_quantity_item=max(d, key=d.get)
    return max_quantity_item

min_price = 1.0
print(f'Общая выручка: {total_revenue(purchases)}')
print(f'Товары по категориям: {items_by_category(purchases)}')
print(f'Покупки дороже {min_price} :{expensive_purchases(purchases, min_price)}')
print(f'Средняя цена по категориям: {average_price_by_category(purchases)}')
print(f'Категория с наибольшим количеством проданных товаров: {most_frequent_category(purchases)}')
