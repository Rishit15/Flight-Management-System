import pymysql as SQ
import tkinter as tk
def flight_depart_return():
    mycon=SQ.connect(host="localhost",user="root",passwd="1234",database="flight")
    mycur=mycon.cursor()
    root = tk.Tk()
    tk.Label(root, text="flight no:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
    flight_no = tk.Entry(root)
    flight_no.grid(row=1, column=1, padx=10, pady=5)
    def submit():
        print(flight_no.get())
        (int(passenger_no_entry.get()))
    # Create a submit button
        
    submit_button = tk.Button(root, text="Submit", command=submit)
    submit_button.grid(row=1, column=0, columnspan=2, pady=10)

    root.mainloop()

    def show_flight_details():
        flight_number = flight_no.get()
        details = 'select date_depart,date_return from book_ticket where  flight_no=flight_number'
        mycur.execute('show tables')
        mycur.execute(details)
        print(mycur.execute(details))
        cnt=mycur.rowcount
        for i in range(cnt):
            data=mycur.fetchone()
            print(data)
flight_depart_return() 
            
    

    

# Create the GUI application
# root = tk.Tk()
# root.title("Flight Date Finder")

# # Create and place the widgets
# tk.Label(root, text="Enter Flight Number:").pack(pady=10)
# entry_flight_number = tk.Entry(root)
# entry_flight_number.pack(pady=5)

# tk.Button(root, text="Get Flight Dates", command=show_flight_details).pack(pady=10)

# label_result = tk.Label(root, text="", font=('Helvetica', 12))
# label_result.pack(pady=10)

# # Run the application
# root.mainloop()


  
