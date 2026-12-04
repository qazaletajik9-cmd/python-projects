import json

tasks = []

def save_tasks():
    with open("tasks.json", "w", encoding="utf-8") as file:
      json.dump(tasks, file, ensure_ascii=False, indent=4)


def get_task_number():
    try:
      return int(input("Enter task number:"))

    except ValueError:
      print("Please enter a valid number!")

      return None


try:
   with open("tasks.json", "r", encoding="utf-8") as file:
      tasks = json.load(file)

except FileNotFoundError:
   tasks = []


while True:
 print("=========================")
 print("     MY TO_DO LIST") 
 print("=========================")  

 print("1. Add a task") 
 print("2. Show all tasks")
 print("3. Mark a task as completed")
 print("4. Delete a task")
 print("5. Exit")

 choice = input("choose an option (1-5):")

 if choice == "1":
   title = input("Enter your task:").strip()

   if title =="":
      print("Task title cannot be empty!")
   
   else:
      duplicate = False

      for task in tasks:
          if task["title"].lower() == title.lower():
             
             duplicate = True
             break

      if duplicate:
         print("This task already exists!")

      else:
          task = {"title": title, "completed": False}


          tasks.append(task)
          save_tasks()
          print("Task added successfully!")

 elif choice == "2":
    if len(tasks) == 0:
       print("Your task list is empty!")

    else:
      print("/nYour Tasks:")
      for number, task in enumerate(tasks, start=1):
          status = "Done" if task["completed"] else "Not Done"
          print(f"{number}.{task["title"]} - {status}")

 elif choice == "3":
      if len(tasks) == 0:
         print("Your task list is empty!")
      else:
         print("/nYour Tasks:")
         
         for number, task in enumerate(tasks, start=1):

             status = "Done" if task["completed"] else "Not Done"
             print(f"{number}.{task['title']}")

         task_number = get_task_number()
         
         if task_number is not None:
            if 1 <= task_number <= len(tasks):

               tasks[task_number - 1] ["completed"] = not  tasks[task_number - 1] ["completed"]
         
               save_tasks()

               if tasks[task_number - 1] ["completed"]:
                  print("Task marked as Done!")
               
               else:
                  print("Task marked as Not Done!")
            else:
               print("Invalid task number!")

 elif choice == "4":
      if len(tasks) == 0:
         print("Your task list is empty!")
      else:
         print("/nYour Task:")

         for number, task in enumerate(tasks, start=1):
            print(f"{number}.{task["title"]}")

         task_number = get_task_number()

      if task_number is not None:
         if 1 <= task_number <= len(tasks):
           
             confirmation = input("Are you sure you want to delete this task? (yes/no):").lower()

             if confirmation == "yes":

                deleted_task = tasks.pop(task_number - 1)
                save_tasks()
                print(f"{deleted_task['title']} deleted successfully!")
            
             elif confirmation == "no":
               print("Deletion cancelled!")
             
             else:
               print("Invalid confirmation!")

         else:
            print("Invalid task number!")

 elif choice == "5":
    print("Goodbey!")
    break

 else:
    print("Invalid option! Please try again.")




































































































































































































































































































































