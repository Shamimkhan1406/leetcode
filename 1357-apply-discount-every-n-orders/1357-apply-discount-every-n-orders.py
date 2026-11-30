class Cashier(object):

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.dict = {}
        self.count = 0
        for i in range(len(products)):
            self.dict[products[i]] = prices[i]
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        

    def getBill(self, product, amount):
        self.count += 1
        bill = 0
        for i in range(len(product)):
            bill += self.dict[product[i]] * amount[i]
        if self.count % self.n == 0:
            bill = bill * (100-self.discount)/100.0
        return bill
        """
        :type product: List[int]
        :type amount: List[int]
        :rtype: float
        """
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)