class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.discount = discount
        self.n = n
        self.countdown = n - 1
        self.prices = {products[i] : prices[i] for i in range(len(products))}

    def getBill(self, product: list[int], amount: list[int]) -> float:

        price = 0
        for i in range(len(product)):
            id = product[i]
            price += amount[i] * self.prices[id]
        
        if self.countdown == 0:
            price = price * (100 - self.discount) / 100
            self.countdown = self.n
        self.countdown -= 1
        return price



# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)