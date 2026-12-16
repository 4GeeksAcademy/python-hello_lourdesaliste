import csv

print("Hello World")

tasks = []

def add_one_task (title):
    tasks.append(title)

def print_list():
    for index, item in enumerate(tasks):
        print(index, item)

def delete_task (number_to_delete):
    return tasks.pop(number_to_delete)

def save_todos():
    with open("todos.csv", "w", newline="") as file:
        writer = csv.writer(file)
        for task in tasks:
            writer.writerow([task])

def load_todos():
    try:
        with open("todos.csv", "r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if row:
                    tasks.append(row[0])
    except FileNotFoundError:
        pass


def add_tasks():
    while True:
        task = input("Introduce una tarea (o escribe salir): ")
        if task.lower() == "salir":
            break
        add_one_task(task)
        print("Tarea añadida correctamente")

def menu():
    continuar = True
    while continuar:
        print("\n===== TO DO LIST =====")
        print("1. Añadir tareas")
        print("2. Mostrar tareas")
        print("3. Eliminar tarea")
        print("4. Salvar tareas en .csv")
        print("5. Cargar .csv")

        option = input("Selecciona una opción: ")

        if option == "1":
            add_tasks()

        elif option == "2":
            print_list()

        elif option == "3":
            print_list()
            number = int(input("Número de tarea a eliminar: "))
            delete_task(number)
   
        elif option == "4":
            save_todos()
            print("Tareas guardadas correctamente")
   
        elif option == "5":
            load_todos()
            print("Tareas cargadas correctamente")
   
        elif option == "6":
            print("¡Hasta pronto!")
            continuar = False

        else:
            print("Opción no válida")



menu()