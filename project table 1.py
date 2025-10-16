import tkinter as tk
import pymysql as SQ

# MySQL connection configuration
config = {
    'host': 'localhost',
    'user': 'root',
    'password': '1234',
    'database': 'flight'
}
def flight_management():
    
# Function to add a flight to the database
    def add_flight(Flight_no, Name, depart, Arrival, KM):
        try:
            connection = SQ.connect(**config)
            cursor = connection.cursor()
            
            # Using parameterized query to avoid SQL injection
            query = "INSERT INTO flight (Flight_no, Name, depart, Arrival, KM) VALUES (%s, %s, %s, %s, %s)"
            data = (Flight_no, Name, depart, Arrival, KM)
            cursor.execute(query, data)
            
            connection.commit()
            print("Flight added successfully!")
    
    
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
                print("MySQL connection is closed")
    
    # Function to create the GUI for adding flights
    def Flight_add_gui():
        root = tk.Tk()
        root.title("Add Flight")
    
        # Create labels and entry widgets for user inputs
        tk.Label(root, text="Flight no:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        Flight_no_entry = tk.Entry(root)
        Flight_no_entry.grid(row=0, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Name:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        Name_entry = tk.Entry(root)
        Name_entry.grid(row=1, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Depart:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        depart_entry = tk.Entry(root)
        depart_entry.grid(row=2, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Arrival:").grid(row=3, column=0, padx=10, pady=5, sticky="e")
        Arrival_entry = tk.Entry(root)
        Arrival_entry.grid(row=3, column=1, padx=10, pady=5)
        
        tk.Label(root, text="KM:").grid(row=4, column=0, padx=10, pady=5, sticky="e")
        KM_entry = tk.Entry(root)
        KM_entry.grid(row=4, column=1, padx=10, pady=5)
    
        # Create a submit button
        def submit():
            add_flight(
                int(Flight_no_entry.get()),
                Name_entry.get(),
                depart_entry.get(),
                Arrival_entry.get(),
                int(KM_entry.get())
            )
    
        submit_button = tk.Button(root, text="Submit", command=submit)
        submit_button.grid(row=5, column=0, columnspan=2, pady=10)
    
        root.mainloop()
    def Flight_modify_gui():
        root = tk.Tk()
        root.title("Modify Flight")
    
        # Create labels and entry widgets for user inputs
        tk.Label(root, text="Flight no:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        Flight_no_entry = tk.Entry(root)
        Flight_no_entry.grid(row=0, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Name:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        Name_entry = tk.Entry(root)
        Name_entry.grid(row=1, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Depart:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        depart_entry = tk.Entry(root)
        depart_entry.grid(row=2, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Arrival:").grid(row=3, column=0, padx=10, pady=5, sticky="e")
        Arrival_entry = tk.Entry(root)
        Arrival_entry.grid(row=3, column=1, padx=10, pady=5)
        
        tk.Label(root, text="KM:").grid(row=4, column=0, padx=10, pady=5, sticky="e")
        KM_entry = tk.Entry(root)
        KM_entry.grid(row=4, column=1, padx=10, pady=5)
    
        # Function to handle modify button click
        def modify():
            modify_flight(
                int(Flight_no_entry.get()),
                Name_entry.get(),
                depart_entry.get(),
                Arrival_entry.get(),
                int(KM_entry.get())
            )
    
        # Create a modify button
        modify_button = tk.Button(root, text="Modify", command=modify)
        modify_button.grid(row=5, column=0, columnspan=2, pady=10)
    
        root.mainloop()
    
    def delete_flight(Flight_no):
        try:
            connection = SQ.connector.connect(**config)
            cursor = connection.cursor()
    
            # Using parameterized query to avoid SQL injection
            query = "DELETE FROM flight WHERE Flight_no = %s"
            cursor.execute(query, (Flight_no,))
            
            connection.commit()
            print(f"Flight with Flight_no {Flight_no} deleted successfully!")
    
        except SQ.connector.Error as err:
            print(f"Error: {err}")
    
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
                print("SQ connection is closed")
    
    # Function to create the GUI for deleting flights
    def Flight_delete_gui():
        root = tk.Tk()
        root.title("Delete Flight")
    
        # Create labels and entry widget for flight number input
        tk.Label(root, text="Flight no:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        Flight_no_entry = tk.Entry(root)
        Flight_no_entry.grid(row=0, column=1, padx=10, pady=5)
    
        # Create a delete button
        def delete():
            delete_flight(int(Flight_no_entry.get()))
    
        delete_button = tk.Button(root, text="Delete", command=delete)
        delete_button.grid(row=1, column=0, columnspan=2, pady=10)
    
    
    def FMmenu_gui():
        root = tk.Tk()
        root.title("FLIGHT MANAGEMENT MENU")
    
        def add_flight():
            Flight_add_gui()
    
        def delete_flight():
            Flight_delete_gui()
            
        def modify_flight():
             Flight_modify_gui()
    
        Add = tk.Button(root, text="Add Flight", command=add_flight)
        Add.grid(row=1, column=0, columnspan=2, pady=10)
    
        Delete = tk.Button(root, text="Delete Flight", command=delete_flight)
        Delete.grid(row=2, column=0, columnspan=2, pady=10)
    
        Modify = tk.Button(root, text="Modify Flight", command=modify_flight)
        Modify.grid(row=3, column=0, columnspan=2, pady=10)
    
        root.mainloop()
    FMmenu_gui()
flight_management()   