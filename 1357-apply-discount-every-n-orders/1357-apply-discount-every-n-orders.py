
class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.count = 0

        # Store product ID and its price
        self.price_map = {}

        for i in range(len(products)):
            self.price_map[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:

        self.count += 1

        # Calculate original bill
        bill = 0

        for i in range(len(product)):
            bill += self.price_map[product[i]] * amount[i]

        # Apply discount to every nth customer
        if self.count % self.n == 0:
            bill = bill * (100 - self.discount) / 100

        return float(bill)
