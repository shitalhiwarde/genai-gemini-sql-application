from dotenv import load_dotenv
print(load_dotenv())

import os
person=os.getenv("NAME")
age=os.getenv("AGE")
city=os.getenv("CITY")

print(person)
print(age)
print(city)