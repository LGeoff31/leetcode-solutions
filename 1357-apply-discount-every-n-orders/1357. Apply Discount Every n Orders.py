class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.counter = 1
        self.n = n
        self.discount = discount
        self.id_to_price = {}

        for i in range(len(products)):
            self.id_to_price[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        total_bill = 0
        for i in range(len(product)):
            total_bill += self.id_to_price[product[i]] * amount[i]
        
        if self.counter % self.n == 0:
            total_bill = total_bill * (100 - self.discount) / 100

        self.counter += 1
        return total_bill
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)