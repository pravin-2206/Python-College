import re

text="My contact number is 9309386814"
result=re.findall(r'\d+',text)
print(result)