"""from tools import package_calculator
print(package_calculator.add(10, 20))"""

from tools.package_calculator import add
print(add(10, 20))
#package → module → function

from tools.message import welcome
welcome()
