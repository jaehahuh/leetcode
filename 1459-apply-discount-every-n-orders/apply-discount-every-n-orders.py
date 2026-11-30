class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.disc= (100 - discount) / 100.0
        self.price_dict = dict(zip(products, prices))
        self.customer_count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1

        subtotal = 0
        for id, num in zip(product, amount):
            subtotal += self.price_dict[id] * num
        
        if self.customer_count % self.n == 0:
            return subtotal * self.disc
        return float(subtotal)

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)