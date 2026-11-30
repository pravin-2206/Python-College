"""Implementation 4
Create a Product class for a shopping system.
Requirements:
1. Constructor should accept:
   - Product ID
   - Product Name
   - Price
   - Quantity
2. Create a method called calculate_total().
3. Calculate:
   Total = Price × Quantity
4. If the total is greater than ₹5,000, give a 10% discount.
5. Return the final amount."""

class Product:
        def __init__(self,p_id,p_name,price,qty):
                self.p_id=p_id
                self.p_name=p_name
                self.price=price
                self.qty=qty
                
        def cal_total(self):
                total=self.price *self.qty
                dic=0
                if total>=5000:
                        dic=(total*10)//100
                # print( "Final amount pay:",total-dic)
                final=total-dic
                return final
                 
p=Product(1,'parle-g',10,1000)
print("Final Amount:",p.cal_total())

p2=Product(2,'parle-g',10,100)
print("Final Amount:",p2.cal_total())
                
                        
