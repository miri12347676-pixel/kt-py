class Product:

    def __init__(self, name, price):
        self.name = name
        self._price = price


    def get_price(self):
        return self._price


    def get_info(self):
        return f"Товар: {self.name}, Цена: {self.get_price()} руб."




class Vegetable(Product):

    def get_info(self):
        return f"[Овощи] {self.name} — {self.get_price()} руб."


class Grain(Product):

    def get_info(self):
        return f"[Крупы] {self.name} — {self.get_price()} руб."


class Household(Product):

    def get_info(self):
        return f"[Хозтовары] {self.name} — {self.get_price()} руб."




class Store:

    def __init__(self, name):
        self.name = name
        self.products_list = []

    def add_product(self, product):
        self.products_list.append(product)

    # Система чека
    def print_receipt(self, cart):
        print("\n" + "=" * 30)
        print(f"       ЧЕК МАГАЗИНА {self.name.upper()}       ")
        print("=" * 30)

        total = 0
        for item in cart:

            print(item.get_info())
            total += item.get_price()

        print("-" * 30)
        print(f"ИТОГО К ОПЛАТЕ: {total} руб.")
        print("=" * 30)




if __name__ == "__main__":
    my_store = Store("Пятерочка")



    for i in range(1, 11):
        my_store.add_product(Vegetable(f"Овощ_{i}", 40 + i * 5))
        my_store.add_product(Grain(f"Крупа_{i}", 50 + i * 3))
        my_store.add_product(Household(f"Хозтовар_{i}", 100 + i * 10))



    print("--- АССОРТИМЕНТ МАГАЗИНА ---")
    for p in my_store.products_list:
        print(p.get_info())



    customer_cart = [
        my_store.products_list[0],
        my_store.products_list[1],
        my_store.products_list[2],
    ]


    my_store.print_receipt(customer_cart)