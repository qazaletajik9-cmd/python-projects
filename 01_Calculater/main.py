def show_menu():
    print("===========================")
    print(      "MY CALCULATER")
    print("===========================")
  
def get_numbers():
  try:
   number1 = float(input("Enter the first number:"))
   number2 = float(input("Enter the second number:"))

   return number1, number2

  except ValueError:
    print("Pleas enter valid numbers!")

    return None

def main():
    running = True

    while running:
      show_menu()
      print("1.Addition (+)")
      print("2.Subtraction (-)")
      print("3.Multiplication (*)")
      print("4.division (/)")
      print("5.Exit")

      try:
       choice=int(input("choose an operation:"))
 
      except ValueError:
       print("Please enter a valid number!")
       continue

      if choice in (1, 2, 3, 4,):
        numbers = get_numbers()

        if numbers is not None:
          number1, number2 = numbers



          if choice == 1:
          
           result = number1 + number2
           print(f"{number1} + {number2} = {result}")

   
          elif choice == 2:
        
           result = number1 - number2
           print(f"{number1} - {number2} = {result}")

          elif choice == 3:

           result = number1 * number2
           print(f"{number1} * {number2} = {result}")

          elif choice == 4:

           if number2 != 0:

            result = number1 / number2
            print(f"{number1} / {number2} = {result}")
    
           else:
            print("Error: cannot divide by zero!")

      elif choice == 5:
        print("Goodbey!")
        running = False
      else:
        print("Inalid choice!")
main()
