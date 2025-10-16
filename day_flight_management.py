import tkinter as tk
import pymysql as SQ

# MySQL connection configuration
config = {
    'host': 'localhost',
    'user': 'root',
    'password': '1234',
    'database': 'flight'
}
def day_flight_management():
    
# Function to add a flight to the database
    def add_flight_schedule(Flight_no, Flight_name, Airport_start, Airport_end, Day, Time, 
                            No_of_economy_seats, No_of_economy_seats_booked, 
                            No_of_business_seats, No_of_business_seats_booked, 
                            charges_economy, charges_business, other_charges, 
                            Gst_number, name_for_gst):
        try:
            connection = SQ.connect(**config)
            cursor = connection.cursor()
            
            query = """INSERT INTO flight_schedule (
                        Flight_no, Flight_name, Airport_start, Airport_end, Day, Time, 
                        No_of_economy_seats, No_of_economy_seats_booked, 
                        No_of_business_seats, No_of_business_seats_booked, 
                        charges_economy, charges_business, other_charges, Gst_number, name_for_gst
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
            data = (
                Flight_no, Flight_name, Airport_start, Airport_end, Day, Time, 
                No_of_economy_seats, No_of_economy_seats_booked, 
                No_of_business_seats, No_of_business_seats_booked, 
                charges_economy, charges_business, other_charges, Gst_number, name_for_gst
            )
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
        tk.Label(root, text="Flight_no:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        Flight_no_entry = tk.Entry(root)
        Flight_no_entry.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(root, text="Flight_name:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        Flight_name_entry = tk.Entry(root)
        Flight_name_entry.grid(row=1, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Airport_start:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        Airport_start_entry = tk.Entry(root)
        Airport_start_entry.grid(row=2, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Airport_end:").grid(row=3, column=0, padx=10, pady=5, sticky="e")
        Airport_end_entry = tk.Entry(root)
        Airport_end_entry.grid(row=3, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Day:").grid(row=4, column=0, padx=10, pady=5, sticky="e")
        Day_entry = tk.Entry(root)
        Day_entry.grid(row=4, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Time:").grid(row=5, column=0, padx=10, pady=5, sticky="e")
        Time_entry = tk.Entry(root)
        Time_entry.grid(row=5, column=1, padx=10, pady=5)
    
        tk.Label(root, text="No_of_economy_seats:").grid(row=6, column=0, padx=10, pady=5, sticky="e")
        No_of_economy_seats_entry = tk.Entry(root)
        No_of_economy_seats_entry.grid(row=6, column=1, padx=10, pady=5)
    
        tk.Label(root, text="No_of_economy_seats_booked:").grid(row=7, column=0, padx=10, pady=5, sticky="e")
        No_of_economy_seats_booked_entry = tk.Entry(root)
        No_of_economy_seats_booked_entry.grid(row=7, column=1, padx=10, pady=5)
    
        tk.Label(root, text="No_of_business_seats:").grid(row=8, column=0, padx=10, pady=5, sticky="e")
        No_of_business_seats_entry = tk.Entry(root)
        No_of_business_seats_entry.grid(row=8, column=1, padx=10, pady=5)
    
        tk.Label(root, text="No_of_business_seats_booked:").grid(row=9, column=0, padx=10, pady=5, sticky="e")
        No_of_business_seats_booked_entry = tk.Entry(root)
        No_of_business_seats_booked_entry.grid(row=9, column=1, padx=10, pady=5)
    
        tk.Label(root, text="charges_economy:").grid(row=10, column=0, padx=10, pady=5, sticky="e")
        charges_economy_entry = tk.Entry(root)
        charges_economy_entry.grid(row=10, column=1, padx=10, pady=5)
    
        tk.Label(root, text="charges_business:").grid(row=11, column=0, padx=10, pady=5, sticky="e")
        charges_business_entry = tk.Entry(root)
        charges_business_entry.grid(row=11, column=1, padx=10, pady=5)
    
        tk.Label(root, text="other_charges:").grid(row=12, column=0, padx=10, pady=5, sticky="e")
        other_charges_entry = tk.Entry(root)
        other_charges_entry.grid(row=12, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Gst_number:").grid(row=13, column=0, padx=10, pady=5, sticky="e")
        Gst_number_entry = tk.Entry(root)
        Gst_number_entry.grid(row=13, column=1, padx=10, pady=5)
    
        tk.Label(root, text="name_for_gst:").grid(row=14, column=0, padx=10, pady=5, sticky="e")
        name_for_gst_entry = tk.Entry(root)
        name_for_gst_entry.grid(row=14, column=1, padx=10, pady=5)
    
        def submit():
            add_flight_schedule(
                int(Flight_no_entry.get()),
                Flight_name_entry.get(),
                Airport_start_entry.get(),
                Airport_end_entry.get(),
                Day_entry.get(),
                Time_entry.get(),
                No_of_economy_seats_entry.get(),
                No_of_economy_seats_booked_entry.get(),
                No_of_business_seats_entry.get(),
                No_of_business_seats_booked_entry.get(),
                charges_economy_entry.get(),
                charges_business_entry.get(),
                other_charges_entry.get(),
                Gst_number_entry.get(),
                name_for_gst_entry.get()
            )
    
        submit_button = tk.Button(root, text="Submit", command=submit)
        submit_button.grid(row=15, column=0, columnspan=2, pady=10)
    
        root.mainloop()
    
    def back():
            FMmenu_gui()
    
            back_button = tk.Button(root, text="BACK TO FLIGHT MENU", command=back)
            back_button.grid(row=6, column=0, columnspan=2, pady=10)
    
            root.mainloop()
    def delete_flight(Flight_no):
        try:
            connection = SQ.connect(**config)
            cursor = connection.cursor()
    
            # Using parameterized query to avoid SQL injection
            query = "DELETE FROM flight_schedule WHERE Flight_no = %s"
            cursor.execute(query, (Flight_no,))
            
            connection.commit()
            print(f"Flight with Flight_no {Flight_no} deleted successfully!")
    
        except SQ.Error as err:
            print(f"Error: {err}")
    
    def Flight_delete_gui():
        root = tk.Tk()
        root.title("Delete Flight")
    
        tk.Label(root, text="Flight no:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        Flight_no_entry = tk.Entry(root)
        Flight_no_entry.grid(row=0, column=1, padx=10, pady=5)
    
        def delete():
            delete_flight(int(Flight_no_entry.get()))
    
        delete_button = tk.Button(root, text="Delete", command=delete)
        delete_button.grid(row=1, column=0, columnspan=2, pady=10)
    
        def back():
            FMmenu_gui()
    
        back_button = tk.Button(root, text="BACK TO FLIGHT MENU", command=back)
        back_button.grid(row=6, column=0, columnspan=2, pady=10)
    
        root.mainloop()
    
    def modify_flight(Flight_no, Flight_name, Airport_start, Airport_end, Day, Time, 
                            No_of_economy_seats, No_of_economy_seats_booked, 
                            No_of_business_seats, No_of_business_seats_booked, 
                            charges_economy, charges_business, other_charges, 
                            Gst_number, name_for_gst):
        try:
            connection = SQ.connect(**config)
            cursor = connection.cursor()
    
            query = '''UPDATE flight SET Flight_name = %s, Airport_start = %s, Airport_end = %s, Day = %s, Time = %s, 
                            No_of_economy_seats = %s, No_of_economy_seats_booked = %s, 
                            No_of_business_seats = %s, No_of_business_seats_booked = %s, 
                            charges_economy = %s, charges_business = %s, other_charges = %s, 
                            Gst_number = %s, name_for_gst = %s WHERE Flight_no = %s'''
            data = ( Flight_name, Airport_start, Airport_end, Day, Time, 
                            No_of_economy_seats, No_of_economy_seats_booked, 
                            No_of_business_seats, No_of_business_seats_booked, 
                            charges_economy, charges_business, other_charges, 
                            Gst_number, name_for_gst, Flight_no)
            cursor.execute(query, data)
            
            connection.commit()
            print(f"Flight with Flight_no {Flight_no} modified successfully!")
    
        except SQ.Error as err:
            print(f"Error: {err}")
    
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
                print("MySQL connection is closed")
    
    def Flight_modify_gui():
        root = tk.Tk()
        root.title("Modify Flight")
    
        tk.Label(root, text="Flight_no:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        Flight_no_entry = tk.Entry(root)
        Flight_no_entry.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(root, text="Flight_name:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        Flight_name_entry = tk.Entry(root)
        Flight_name_entry.grid(row=1, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Airport_start:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        Airport_start_entry = tk.Entry(root)
        Airport_start_entry.grid(row=2, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Airport_end:").grid(row=3, column=0, padx=10, pady=5, sticky="e")
        Airport_end_entry = tk.Entry(root)
        Airport_end_entry.grid(row=3, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Day:").grid(row=4, column=0, padx=10, pady=5, sticky="e")
        Day_entry = tk.Entry(root)
        Day_entry.grid(row=4, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Time:").grid(row=5, column=0, padx=10, pady=5, sticky="e")
        Time_entry = tk.Entry(root)
        Time_entry.grid(row=5, column=1, padx=10, pady=5)
    
        tk.Label(root, text="No_of_economy_seats:").grid(row=6, column=0, padx=10, pady=5, sticky="e")
        No_of_economy_seats_entry = tk.Entry(root)
        No_of_economy_seats_entry.grid(row=6, column=1, padx=10, pady=5)
    
        tk.Label(root, text="No_of_economy_seats_booked:").grid(row=7, column=0, padx=10, pady=5, sticky="e")
        No_of_economy_seats_booked_entry = tk.Entry(root)
        No_of_economy_seats_booked_entry.grid(row=7, column=1, padx=10, pady=5)
    
        tk.Label(root, text="No_of_business_seats:").grid(row=8, column=0, padx=10, pady=5, sticky="e")
        No_of_business_seats_entry = tk.Entry(root)
        No_of_business_seats_entry.grid(row=8, column=1, padx=10, pady=5)
    
        tk.Label(root, text="No_of_business_seats_booked:").grid(row=9, column=0, padx=10, pady=5, sticky="e")
        No_of_business_seats_booked_entry = tk.Entry(root)
        No_of_business_seats_booked_entry.grid(row=9, column=1, padx=10, pady=5)
    
        tk.Label(root, text="charges_economy:").grid(row=10, column=0, padx=10, pady=5, sticky="e")
        charges_economy_entry = tk.Entry(root)
        charges_economy_entry.grid(row=10, column=1, padx=10, pady=5)
    
        tk.Label(root, text="charges_business:").grid(row=11, column=0, padx=10, pady=5, sticky="e")
        charges_business_entry = tk.Entry(root)
        charges_business_entry.grid(row=11, column=1, padx=10, pady=5)
    
        tk.Label(root, text="other_charges:").grid(row=12, column=0, padx=10, pady=5, sticky="e")
        other_charges_entry = tk.Entry(root)
        other_charges_entry.grid(row=12, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Gst_number:").grid(row=13, column=0, padx=10, pady=5, sticky="e")
        Gst_number_entry = tk.Entry(root)
        Gst_number_entry.grid(row=13, column=1, padx=10, pady=5)
    
        tk.Label(root, text="name_for_gst:").grid(row=14, column=0, padx=10, pady=5, sticky="e")
        name_for_gst_entry = tk.Entry(root)
        name_for_gst_entry.grid(row=14, column=1, padx=10, pady=5)
    
    
        def modify():
            modify_flight(
                  int(Flight_no_entry.get()),
                Flight_name_entry.get(),
                Airport_start_entry.get(),
                Airport_end_entry.get(),
                Day_entry.get(),
                Time_entry.get(),
                No_of_economy_seats_entry.get(),
                No_of_economy_seats_booked_entry.get(),
                No_of_business_seats_entry.get(),
                No_of_business_seats_booked_entry.get(),
                charges_economy_entry.get(),
                charges_business_entry.get(),
                other_charges_entry.get(),
                Gst_number_entry.get(),
                name_for_gst_entry.get()
            )
    
        modify_button = tk.Button(root, text="Modify", command=modify)
        modify_button.grid(row=15, column=0, columnspan=2, pady=10)
    
        def back():
            FMmenu_gui()
    
        back_button = tk.Button(root, text="BACK TO FLIGHT MENU", command=back)
        back_button.grid(row=16, column=0, columnspan=2, pady=10)
    
       # root.mainloop()
    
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

