# sales analysis

import numpy as np

sales=np.array([
        [100,520,962,456,235],
        [580,452,120,132,451],
        [123,321,125,452,468]
])
print(sales)

product=np.array(["Laptop","Mouse","Speaker","Mobile","Headphone","laptop-satand"])
print("Row Wise:")
total_sales=sales.sum(axis=0)
print(total_sales)

print("column wise:")
total_sales=sales.sum(axis=1)
print(total_sales)

# avg sales 
daily_avg=sales.mean(axis=0)
print(daily_avg)

# best selling product

print(product[np.argmax(total_sales)])