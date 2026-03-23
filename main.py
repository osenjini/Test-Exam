from priority import priority
from task import task
from TaskStack import Taskstack 
import pandas as pd
class Main:

    stack= TaskStack()
    data_set= stack.to_list()
    df= pd.DataFrame(data_set)

    def display_menu():
        print("Welcome")
        print("1. Add Task")
        print("2. Process task")
        print("3. Display All Task")
        print("4. Display Average Complrtion Time")
        print("5. Display Visualize Task Data")
        print("6. Exit")

        choice = 0
        while True:
            choice = input("Enter one option")
            if choice.isdigit():
                choice = int(choice)
                break
        return choice
    
    def add_task():
        taskid=0
        while True:
            taskid=input("Enter task id:")
            if taskid.isdigit():
                taskid=int(taskid)
                break
        name=input("Enter name:")
        description=input("Enter description")
        priority = 0
        while True:
            priority = input("Enter Priority Level; LOW =1, MEDIUM = 2, HIGH = 3")
            if priority.isdigit():
                priority = int(priority)
                if priority == 1:
                    priority = priority.LOW
                    break
                elif priority == 2:
                    priority = priority.MEDIUM
                    break
                elif priority == 3:
                    priority = priority.HIGH
                    break
                else:
                    print("Enter valid priority level")
        time = 0
        while True:
            time = input("Enter Compeletion time")
            if time.isdigit():
                time = int(time)
                break
        task = task(taskid,name,description,priority,time)
        print(task)  
        Main.stack.push_task(task)


    def select_option():
        choice = Main.display_menu()
        if (choice == 1):
            Main.add_task()
        elif (choice == 2):
            Main.stack.pop_task()
        elif (choice == 3):
            Main.stack.display_tasks()
        elif(choice == 4):
            pass
        elif (choice == 5):
            pass
        elif (choice == 6):
            exit()
        else:
            print("Enter valid option")


if __name__ == "__main__":
    Main.select_option()
