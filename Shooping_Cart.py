class ShoppingCart:
    products={'iPhone':5,'iMac':3,'iPad':6,'iWatch':4}
    prices={'iPhone':1000,'iMac':3000,'iPad':2500,'iWatch':1750}
    
    def __init__(self):
        self.cart=[]
    
    def add_items(self,name,qty):
        if name not in ShoppingCart.products.keys():
            raise Exception('Product not available')
        if qty<=0:
            raise Exception('Invalid Quantity')
        if qty>ShoppingCart.products[name]:
            raise Exception(f' Product is out of stock')
        item={'name':name,'quantity':qty,'price':ShoppingCart.prices[name]}
        self.cart.append(item)
        ShoppingCart.products[name]=ShoppingCart.products[name]-qty
        
    
    def remove_items(self,name):
        for item in self.cart:
            if name == item["name"]:
                if item["quantity"]==1:
                    self.cart.remove(item)
                else:
                    item["quantity"]=item['quantity']-1
                    
    def view_cart(self):
        if not self.cart:
            print("Cart is Empty")
            return         
        
        for item in self.cart:
            print(item['name'],'-->',item['quantity'],'*',item['price'])
            
    def total_bill(self):
        total=0.0
        for item in self.cart:
            total = total+item['quantity']*item['price']
        return total
    
Cart=ShoppingCart()
Cart.add_items('iPhone',4)
Cart.add_items('iMac',1)
Cart.view_cart()
print("Total=",Cart.total_bill())

print(Cart.__dict__)