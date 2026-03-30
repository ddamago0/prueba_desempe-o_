
"""
Validations of inputs
*Valid string
*Valid int
*Valid float 
"""
def input_string(msg):
    valid_str = True
    while valid_str:
        value = input(msg).strip()

        if value == "":
            print ("Error: cannot be empty.")

        elif not value.replace(" ","").isalpha():
            print ("Error: only letters are allowed.")

        else:
            return value
        
def input_int(msg):
    valid_int = True
    while valid_int:
        try:
            value = int (input(msg))

            if value <= 0:
                print ("Error: must be positive.")

            else:
                return value
            
        except ValueError:
            print ("Error: Enter a valid integer.")

def input_float(msg):
    valid_float = True
    while valid_float:
        try:
            value = float (input(msg))

            if value <= 0:
                print ("Error: must be positive.")

            else:
                return value
            
        except ValueError:
            print ("Error: Enter a valid number.")


# Register student
def add_student(inventario, name, identity, age, program, stade ):

    students = {
        "Name": name,
        "Identity": identity,
        "Age": age,
        "Program": program,
        "Stade": stade
    }
    inventario.append(students)



# Show summary students
def show_students(inventario):

    if len(inventario) == 0:
        print ("The list of students is empty.")
        return
    
    for students in inventario:
        print (f"Student: {students['Name']} | Identity: {students['Identity']} | Age: {students['Age']} | Program: {students['Program']} | Stade: {students['Stade']} ")


# Search student        
def search_student(inventario, identity):

    for students in inventario:
        
        if students ["Identity"] == identity:
            print (f"Student: {students['Name']} | Identity: {students['Identity']} | Age: {students['Age']} | Program: {students['Program']} | Stade: {students['Stade']} ")
        
        else:
                print ("\nStudent not found.\n")
    return None



# Update student
def update_student(inventario,identity):

    for students in inventario:

        if students["Identity"] == identity:
            students["Age"] = input_int ("New age: ")
            students["Program"] = input_string ("New program: ")
            students["Stade"] = input_string ("New stade: ")
            print ("Student update.")
        
    return None


# Delete student

def delete_student (inventario, identity):
    for students in inventario:
        if students["Identity"] == identity:
            inventario.remove(students)
            print ("Delete student.")
            
    return None



        


