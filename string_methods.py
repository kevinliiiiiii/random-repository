name = input("Enter your full name: ")
phone_number = input("Enter your phone number: ")


#result = len(name) #space also count as 1
#result = name.find("k")
#result = name.rfind("o")
#result = name.capitalize()
#result = name.upper()
#result = name.isdigit()
#result = name.isalpha()
result = phone_number.count("-")
phone_number = phone_number.replace("-", " ")


print(result)
print(phone_number)