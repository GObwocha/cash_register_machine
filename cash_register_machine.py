shopping_cart = {}
sale_items = {"Smart Phone":300, "Smart TV":220,"Gaming Console":150}
_sum = 0


class ProgramException(Exception):
    pass

class NotOnSaleError(ProgramException):
    def __init__(self,item,msg=" not on sale"):
        super().__init__(item+msg)
        self._item = item
    
class LessPaymentError(ProgramException):
    def __init__(self,msg="Insufficient amount"):
        super().__init__(msg)


def menu():
    global shopping_cart
    print("Items For Sale")
    for key,value in sale_items.items():
        print(key,value,sep='\t')

def get_item():
    item = input("Enter the item you want to add to the shopping cart, and 'end' after you finish\n")
    return item

def add_item(item):
    global shopping_cart,sale_items
    if item in sale_items:
        shopping_cart[item] = sale_items[item]
    else:
        try:
            if item != "end":
                raise NotOnSaleError(item)
        except NotOnSaleError:
            print("NotOnSale: {} not for sale".format(item))
            main()

def get_amount():
    amount = int(input("Enter the amount of money you want to pay\n"))
    return amount

def calculate_total_price():
    global _sum,shopping_cart
    _sum = sum(shopping_cart.values())
    def discount(_sum):
        if _sum > 400:
            _sum = _sum * 0.9
        return _sum
    _sum = discount(_sum)
    print("The total amount payable is ",_sum)
    return _sum

def pay(amount):
    global _sum
    _sum = calculate_total_price()
    if _sum <= amount:
        change = amount - _sum
        print("Thank you for the purchase")
        if change:
            print("Change: ",change)
    elif _sum > amount:
        try:
            raise LessPaymentError()
        except LessPaymentError:
            print("LessPaymentError: Insufficient amount")
            main()

def main():
    menu()
    while True:
        item = get_item()
        if item == "end":
            break
        add_item(item)
    amount = get_amount()
    pay(amount)
    exit()


if __name__ == "__main__":
    main()