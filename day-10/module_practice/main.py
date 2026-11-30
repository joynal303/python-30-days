"""import calculator

print(calculator.add(10, 5))
print(calculator.sub(10, 5))"""

"""from calculator import add, sub

print(add(10, 5))
print(sub(10, 5))"""

"""import calculator as cal

print(cal.add(10, 5))
print(cal.sub(10, 5))"""

#একই module-এর সব function import

from calculator import *

print(add(10, 5))
print(sub(10, 5))

"""কটা গুরুত্বপূর্ণ practical note: import * শেখার জন্য ঠিক আছে,
 কিন্তু real project-এ সাধারণত এটা avoid করা হয়,
  কারণ কোন function কোথা থেকে এসেছে বোঝা কঠিন হতে পারে।"""