import re

text="My contact number is 9309386814"
result=re.findall(r'\d+',text)
print(result)

import re

text="python is powerful"

print(re.findall("python",text))
print(re.findall("powerful",text))