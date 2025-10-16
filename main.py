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
            root = tk.Tk()
            back_button = tk.Button(root, text="BACK TO FLIGHT MENU", command=back)
            back_button.grid(row=6, column=0, columnspan=2, pady=10)
    
            #root.mainloop()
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

def ticket_management():
    
    def book_ticket(passenger_no, name,address,phone_no,return_ticket,date_depart,date_return,time, charges , other_charges, total_charges, flight_no):
    
        mycur=config.cursor()
        print(mycur.execute("insert into book_ticket values (%d,'%s','%s',%d,%d,'%s','%s',%d,%d,%d,%d,%d)"%(passenger_no, name,address,phone_no,return_ticket,date_depart,date_return,time, charges , other_charges, total_charges, flight_no)))
    
        config.commit()
    
    
    def book_tickets_gui():
        root = tk.Tk()
    
        # Create labels and entry widgets for user inputs
        tk.Label(root, text="Passenger no:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        passenger_no_entry = tk.Entry(root)
        passenger_no_entry.grid(row=0, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Name:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        name_entry = tk.Entry(root)
        name_entry.grid(row=1, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Address:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        address_entry = tk.Entry(root)
        address_entry.grid(row=2, column=1, padx=10, pady=5)
       
        tk.Label(root, text="Phone no:").grid(row=3, column=0, padx=10, pady=5, sticky="e")
        phone_no_entry = tk.Entry(root)
        phone_no_entry.grid(row=3, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Return ticket:").grid(row=4, column=0, padx=10, pady=5, sticky="e")
        return_ticket_entry = tk.Entry(root)
        return_ticket_entry.grid(row=4, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Date depart:").grid(row=5, column=0, padx=10, pady=5, sticky="e")
        date_depart_entry = tk.Entry(root)
        date_depart_entry.grid(row=5, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Date return:").grid(row=6, column=0, padx=10, pady=5, sticky="e")
        return_date_entry = tk.Entry(root)
        return_date_entry.grid(row=6, column=1, padx=10, pady=5)
    
        tk.Label(root, text="Time:").grid(row=7, column=0, padx=10, pady=5, sticky="e")
        Time_entry = tk.Entry(root)
        Time_entry.grid(row=7, column=1, padx=10, pady=5)
    
        tk.Label(root, text="charges:").grid(row=8, column=0, padx=10, pady=5, sticky="e")
        charges_entry = tk.Entry(root)
        charges_entry.grid(row=8, column=1, padx=10, pady=5)
    
        tk.Label(root, text="other charges:").grid(row=9, column=0, padx=10, pady=5, sticky="e")
        other_charges_entry = tk.Entry(root)
        other_charges_entry.grid(row=9, column=1, padx=10, pady=5)
        
        tk.Label(root, text="flight no:").grid(row=10, column=0, padx=10, pady=5, sticky="e")
        flight_no_entry = tk.Entry(root)
        flight_no_entry.grid(row=10, column=1, padx=10, pady=5)
    
        def submit():
            total_charges = int(charges_entry.get()) + int(other_charges_entry.get())
            print(name_entry.get())
            print(passenger_no_entry.get())
            book_ticket(int(passenger_no_entry.get()), name_entry.get(), address_entry.get(),int(phone_no_entry.get()),int(return_ticket_entry.get()),date_depart_entry.get(),return_date_entry.get(),int(Time_entry.get()),int(charges_entry.get()),int(other_charges_entry.get()),int(total_charges),int(flight_no_entry.get()))
        
            
        submit_button = tk.Button(root, text="Submit", command=submit)
        submit_button.grid(row=11, column=0, columnspan=2, pady=10)
        
        root.mainloop()
    
    def delete_user_info():
        config=SQ.connect(host="localhost",user="root",passwd="1234",database="flight")
        mycur=config.cursor()
        root = tk.Tk()
    
        tk.Label(root, text="passenger no:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        passenger_no = tk.Entry(root)
        passenger_no.grid(row=1, column=1, padx=10, pady=5)
        def delete():
            delete_query = "DELETE FROM book_ticket WHERE passenger_no =%d"%(int(passenger_no.get()))
            mycur.execute(delete_query)
            config.commit()
        submit_button = tk.Button(root, text="delete", command=delete)
        submit_button.grid(row=2, column=0, columnspan=2, pady=10)
        root.mainloop()
    
    def ticket_management():
        config=SQ.connect(host="localhost",user="root",passwd="1234",database="flight")
        mycur=config.cursor()
        root = tk.Tk()
        ticket_booking = tk.Button(root, text="book a ticket", command=book_tickets_gui)
        ticket_booking.grid(row=2, column=0, columnspan=2, pady=10)
        cancel_button = tk.Button(root, text="cancel a ticket", command=delete_user_info)
        cancel_button.grid(row=3, column=0, columnspan=2, pady=10)
        tatkal_booking_button = tk.Button(root, text="book a tatkal ticket", command=book_tickets_gui)
        tatkal_booking_button.grid(row=4, column=0, columnspan=2, pady=10)
    ticket_management()
def query1():   
    def flight():
        def fetch_flight_schedule(flight_no):
            conn =SQ.connect(**config)
            cursor = conn.cursor()
            query = """SELECT Arrival, Depart FROM flight WHERE Flight_no = %s"""
            cursor.execute(query, (flight_no,))
            results = cursor.fetchall()
            conn.close()
            return results
    
        def show_schedule():
            flight_no = flight_no_entry.get()  
            flights = fetch_flight_schedule(flight_no)  
    
            if flights:
                result_text = "\n".join([f"Arrival: {flight[0]}, Depart: {flight[1]}" for flight in flights])
            else:
                result_text = "This Flight is not available"
    
            result_label.config(text=result_text)
    
        def go_back():
            root.destroy()
            query()
    
        root = tk.Tk()
        root.title("Flight Schedule")
    
        tk.Label(root, text="Enter the Flight number").pack(pady=5)
        flight_no_entry = tk.Entry(root) 
        flight_no_entry.pack(pady=5)
    
        search_button = tk.Button(root, text="Show Schedule", command=show_schedule)
        search_button.pack(pady=10)
    
        result_label = tk.Label(root, text="", justify=tk.LEFT, wraplength=500)
        result_label.pack(pady=10)
    
        back_button = tk.Button(root, text="Back", command=go_back)
        back_button.pack(pady=5)
    
        root.mainloop()
    
    def availability():
        def fetch_flight_details(date, time):
            conn =SQ.connect(**config)
            cursor = conn.cursor()
            query = """SELECT Flight_no, Flight_name, Airport_start, Airport_end, Time
                     FROM flight_schedule
                     WHERE Date_depart = %s AND Time = %s"""
            cursor.execute(query, (date, time))
            results = cursor.fetchall()
            cursor.close()
            conn.close()
            return results
    
        def show_schedule():
            date = date_entry.get()
            time = time_entry.get()
            flights = fetch_flight_details(date, time)
    
            if flights:
                result_text = "\n".join([f"Flight No: {flight[0]}, Flight Name: {flight[1]}, Start: {flight[2]}, End: {flight[3]}, Time: {flight[4]}" for flight in flights])
            else:
                result_text = "No flights found."
    
            result_label.config(text=result_text)
    
        def go_back():
            root.destroy()
            query()
    
        root = tk.Tk()
        root.title("Flight Schedule")
    
        tk.Label(root, text="Enter Date (YYYY-MM-DD):").pack(pady=5)
        date_entry = tk.Entry(root)
        date_entry.pack(pady=5)
    
        tk.Label(root, text="Enter Time (HHMM):").pack(pady=5)
        time_entry = tk.Entry(root)
        time_entry.pack(pady=5)
    
        search_button = tk.Button(root, text="Show Details", command=show_schedule)
        search_button.pack(pady=10)
    
        result_label = tk.Label(root, text="", justify=tk.LEFT)
        result_label.pack(pady=10)
    
        back_button = tk.Button(root, text="Back", command=go_back)
        back_button.pack(pady=5)
    
        root.mainloop()
    
    def passenger_info():
        def fetch_passenger_details(passenger_no):
            conn =SQ.connect(**config)
            cursor = conn.cursor()
            query = """SELECT Flight_no, Passenger_no, Name, Address, Phone_number
                       FROM book_ticket
                       WHERE Passenger_no = %s"""
            cursor.execute(query, (passenger_no,))
            results = cursor.fetchall()
            cursor.close()
            conn.close()
            return results
    
        def show_flights():
            passenger_no = passenger_no_entry.get()
    
            #try:

            #flights = fetch_passenger_details(passenger_no)
            #exceptSQ.Error as err:
            #tk.showerror("Database Error", f"Error: {err}")
            #return
    
            if flights:
                result_text = "\n".join([f"Flight No: {flight[0]}, Passenger No: {flight[1]}, Name: {flight[2]}, Address: {flight[3]}, Phone No: {flight[4]}" for flight in flights])
            else:
                result_text = "No passenger details found."
    
            result_label.config(text=result_text)
    
        def go_back():
            root.destroy()
            query()
    
        root = tk.Tk()
        root.title("Passenger Details Lookup")
    
        tk.Label(root, text="Enter Passenger Number:").pack(pady=5)
        passenger_no_entry = tk.Entry(root)
        passenger_no_entry.pack(pady=5)
    
        search_button = tk.Button(root, text="Show Passenger Details", command=show_flights)
        search_button.pack(pady=10)
    
        result_label = tk.Label(root, text="", justify=tk.LEFT)
        result_label.pack(pady=10)
    
        back_button = tk.Button(root, text="Back", command=go_back)
        back_button.pack(pady=5)
    
        root.mainloop()
    
    def query():
        def open_flight_schedule():
            root.destroy()  
            flight()  
    
        def open_flight_details():
            root.destroy()  
            availability()  
    
        def open_passenger_details():
            root.destroy()  
            passenger_info()
    
        root = tk.Tk()
        root.title("Flight Information System")
    
        tk.Label(root, text="Select an option:", font=("Arial", 16)).pack(pady=20)
    
        flight_schedule_button = tk.Button(root, text="Flight Schedule by Flight No", command=open_flight_schedule)
        flight_schedule_button.pack(pady=10)
    
        flight_details_button = tk.Button(root, text="Flight Details by Date and Time", command=open_flight_details)
        flight_details_button.pack(pady=10)
    
        passenger_details_button = tk.Button(root, text="Passenger Details by Passenger No", command=open_passenger_details)
        passenger_details_button.pack(pady=10)
    
        root.mainloop()
    
    query()

def date_wise_report():
        def fetch_flight_schedule(date):
            """Fetch flight schedule from the database based on the given date."""
        
            conn =SQ.connect(**config)
            cursor = conn.cursor()
            query = """SELECT Flight_no, Passenger_no, Name, Address,  phone_number, Return_ticket,
                              Date_depart, Date_return, Time, charges, Other_charges, Total_charges
                       FROM book_ticket
                       WHERE Date_depart = %s"""
            cursor.execute(query, (date,))
            results = cursor.fetchall()
            conn.close()
            return results
            return []
        
        def show_schedule():
            """Fetch and display the flight schedule based on the user input."""
            date = date_entry.get()
            flights = fetch_flight_schedule(date)
            
            if flights:
                result_text = "\n".join([
                    (f"Flight No: {flight[0]}, Passenger No: {flight[1]}, Name: {flight[2]}, Address: {flight[3]}, "
                     f"phone_number: {flight[4]}, Return Ticket: {flight[5]}, Departure Date: {flight[6]}, "
                     f"Return Date: {flight[7]}, Time: {flight[8]}, Charges: {flight[9]}, "
                     f"Other Charges: {flight[10]}, Total Charges: {flight[11]}")
                    for flight in flights
                ])
            else:
                result_text = "No flights found for the selected date."
            
            result_label.config(text=result_text)
        
        
        root = tk.Tk()
        root.title("Flight Schedule")
        
        
        tk.Label(root, text="Enter Date (YYYY-MM-DD):").pack(pady=5)
        date_entry = tk.Entry(root)
        date_entry.pack(pady=5)
        
        search_button = tk.Button(root, text="Show Schedule", command=show_schedule)
        search_button.pack(pady=10)
        
        result_label = tk.Label(root, text="", justify=tk.LEFT, wraplength=500)
        result_label.pack(pady=10)

def Flight_Management_System():
    def end():
        root.destroy()
        end()
    
    root = tk.Tk()
    root.title("Flight Management System")
    
    tk.Label(root, text="Flight Management System:", font=("Arial", 21)).pack(pady=20)
    flight_management_button = tk.Button(root, text="Flight management", command=flight_management)
    flight_management_button.pack(pady=10)
    
    day_flight_management_button = tk.Button(root, text="day flight management", command=day_flight_management)
    day_flight_management_button.pack(pady=10)
    
    ticket_management_button = tk.Button(root, text="ticket management", command=ticket_management)
    ticket_management_button.pack(pady=10)
    
    query_button = tk.Button(root, text="query", command=query1)
    query_button.pack(pady=10)
    
    date_wise_report_button = tk.Button(root, text="date wise report", command=date_wise_report)
    date_wise_report_button.pack(pady=10)
    
    End_button = tk.Button(root, text="exit", command=end)
    End_button.pack(pady=10)
    root.mainloop()
Flight_Management_System()
    
           