# electricity consumption analysis

import numpy as np

units=np.array([[2.5,3.4,5.0,1.0],
               [1.2,1.5,2.2,3.1],
               [1.0,5.1,3.5,1.5]
               ])

print(units)

print("Avg consumption")
print("avg :",np.mean(units))

print("Consumption variation:",np.std(units))

print("Pean consumption :",np.max(units))
print("Peak hour :",np.argmax(units))

