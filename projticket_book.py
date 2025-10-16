import pymysql as SQ
import tkinter as tk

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
        # Create a submit button
            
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
    