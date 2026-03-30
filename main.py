# Tittle: system of student
from functions import *

def menu():
    inventario = []
    running = True

    while running:
        print("\n--- MENU ---\n")
        print("1. Add student")
        print("2. Show students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Exit")

        option = input ("\nSelect an option: ")
        
        
        #Opcion 1 (add student.)
        if option == "1":
            
            #update stade!!!!
            name = input_string ("Name student: ")
            i = input_int ("Enter ID of student: ")
            age = input_int("Enter age of student: ")
            program = input_string ("Enter of program: ")
            stade = input_string ("Enter of stade (True or False): ")

            add_student(inventario, name, i, age, program, stade)
            print ("\nSaved student.\n")


        # Option 2 (show summary of students.)
        elif option == "2":
            show_students(inventario)


        # Option 3 (Search student.)
        elif option == "3":
            name_ = input_int("ID of student: ")
            s = search_student(inventario, name_)

            if s:
                print (s)

        #Option 4 (update student.)
        elif option == "4":
            name_ = input_int("ID of student: ")
            a = update_student (inventario, name_)

            if a:
                print (a)


        #Option 5 (Delete student.)
        elif option == "5":
            name_ = input_int("Enter indetity to delete: ")
            e = delete_student(inventario, name_)
            if e:
                print (e)

        elif option == "6":
            print ("leaving...")
            running = False

        else:
            print ("invalid option.")

if __name__ == "__main__":
    menu()