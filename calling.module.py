import password_tools
choice = input("1- Generate Password\n2- Check Password\nChoose: ")
if choice == "1":
 length = int(input("Enter Your password length:"))
 password = password_tools.generate_password(length)
 print("your password is ",password)

elif choice == "2":
  password = input("Enter password to check: ")
  print("your password strength is",password_tools.check_password(password))

else:
  print("invalid input")




