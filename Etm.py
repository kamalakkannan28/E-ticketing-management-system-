import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# ---------------- Dummy Databases ----------------
passengers = {}  # {passenger_id: {"name": "Kamal", "password": "1234"}}
admins = {"admin": {"name": "Administrator", "password": "admin123"}}

schedules = {
    "S001": {"route": "City A - City B", "time": "10:00 AM", "seats": 50},
    "S002": {"route": "City B - City C", "time": "02:00 PM", "seats": 40},
}

bookings = []  # List of bookings {pid, schedule_id, time, status}


# ---------------- Passenger Dashboard ----------------
def open_passenger_dashboard(pid):
    dash = tk.Tk()
    dash.title("Passenger Dashboard")
    dash.geometry("400x450")

    tk.Label(dash, text=f"Welcome {passengers[pid]['name']}", font=("Arial", 14, "bold")).pack(pady=10)

    def search_schedule():
        search_window = tk.Toplevel(dash)
        search_window.title("Available Schedules")
        tk.Label(search_window, text="Schedule ID | Route | Time | Seats", font=("Arial", 10, "bold")).pack()
        for sid, details in schedules.items():
            tk.Label(
                search_window,
                text=f"{sid} | {details['route']} | {details['time']} | {details['seats']}"
            ).pack()

    def book_ticket():
        book_window = tk.Toplevel(dash)
        book_window.title("Book Ticket")

        tk.Label(book_window, text="Enter Schedule ID:").pack()
        schedule_id_entry = tk.Entry(book_window)
        schedule_id_entry.pack()

        def confirm_booking():
            sid = schedule_id_entry.get()
            if sid in schedules and schedules[sid]["seats"] > 0:
                schedules[sid]["seats"] -= 1
                bookings.append({
                    "pid": pid,
                    "schedule_id": sid,
                    "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                    "status": "Booked"
                })
                messagebox.showinfo("Success", "Ticket booked successfully!")
                book_window.destroy()
            else:
                messagebox.showerror("Error", "Invalid Schedule ID or no seats available!")

        tk.Button(book_window, text="Confirm Booking", command=confirm_booking).pack(pady=5)

    def cancel_ticket():
        cancel_window = tk.Toplevel(dash)
        cancel_window.title("Cancel Ticket")

        tk.Label(cancel_window, text="Enter Schedule ID to Cancel:").pack()
        cancel_id_entry = tk.Entry(cancel_window)
        cancel_id_entry.pack()

        def confirm_cancel():
            sid = cancel_id_entry.get()
            for booking in bookings:
                if booking["pid"] == pid and booking["schedule_id"] == sid and booking["status"] == "Booked":
                    booking["status"] = "Cancelled"
                    schedules[sid]["seats"] += 1
                    messagebox.showinfo("Cancelled", "Your ticket has been cancelled.")
                    cancel_window.destroy()
                    return
            messagebox.showerror("Error", "No active booking found for this schedule!")

        tk.Button(cancel_window, text="Cancel Ticket", command=confirm_cancel).pack(pady=5)

    def view_booking_history():
        history_window = tk.Toplevel(dash)
        history_window.title("Booking History")
        tk.Label(history_window, text="Schedule ID | Date | Status", font=("Arial", 10, "bold")).pack()
        for booking in bookings:
            if booking["pid"] == pid:
                tk.Label(
                    history_window,
                    text=f"{booking['schedule_id']} | {booking['time']} | {booking['status']}"
                ).pack()

    tk.Button(dash, text="Search Schedule", width=20, command=search_schedule).pack(pady=5)
    tk.Button(dash, text="Book Ticket", width=20, command=book_ticket).pack(pady=5)
    tk.Button(dash, text="Cancel Ticket", width=20, command=cancel_ticket).pack(pady=5)
    tk.Button(dash, text="View Booking History", width=20, command=view_booking_history).pack(pady=5)
    tk.Button(dash, text="Logout", width=20, command=lambda: [dash.destroy(), main_login()]).pack(pady=5)

    dash.mainloop()


# ---------------- Admin Dashboard ----------------
def open_admin_dashboard():
    dash = tk.Tk()
    dash.title("Admin Dashboard")
    dash.geometry("400x400")

    tk.Label(dash, text="Welcome Admin", font=("Arial", 14, "bold")).pack(pady=10)

    def add_schedule():
        add_window = tk.Toplevel(dash)
        add_window.title("Add Schedule")

        tk.Label(add_window, text="Schedule ID").pack()
        sid_entry = tk.Entry(add_window)
        sid_entry.pack()

        tk.Label(add_window, text="Route").pack()
        route_entry = tk.Entry(add_window)
        route_entry.pack()

        tk.Label(add_window, text="Time").pack()
        time_entry = tk.Entry(add_window)
        time_entry.pack()

        tk.Label(add_window, text="Seats").pack()
        seats_entry = tk.Entry(add_window)
        seats_entry.pack()

        def save_schedule():
            sid = sid_entry.get()
            if sid in schedules:
                messagebox.showerror("Error", "Schedule ID already exists!")
            else:
                schedules[sid] = {
                    "route": route_entry.get(),
                    "time": time_entry.get(),
                    "seats": int(seats_entry.get())
                }
                messagebox.showinfo("Success", "Schedule added successfully!")
                add_window.destroy()

        tk.Button(add_window, text="Add", command=save_schedule).pack(pady=5)

    def delete_schedule():
        delete_window = tk.Toplevel(dash)
        delete_window.title("Delete Schedule")

        tk.Label(delete_window, text="Enter Schedule ID to Delete").pack()
        sid_entry = tk.Entry(delete_window)
        sid_entry.pack()

        def confirm_delete():
            sid = sid_entry.get()
            if sid in schedules:
                del schedules[sid]
                messagebox.showinfo("Deleted", "Schedule deleted successfully!")
                delete_window.destroy()
            else:
                messagebox.showerror("Error", "Invalid Schedule ID!")

        tk.Button(delete_window, text="Delete", command=confirm_delete).pack(pady=5)

    def generate_report():
        report_window = tk.Toplevel(dash)
        report_window.title("Generate Reports")
        tk.Label(report_window, text="All Bookings", font=("Arial", 10, "bold")).pack()

        for booking in bookings:
            tk.Label(
                report_window,
                text=f"Passenger: {passengers[booking['pid']]['name']} | "
                     f"Schedule: {booking['schedule_id']} | Status: {booking['status']}"
            ).pack()

    tk.Button(dash, text="Add Schedule", width=20, command=add_schedule).pack(pady=5)
    tk.Button(dash, text="Delete Schedule", width=20, command=delete_schedule).pack(pady=5)
    tk.Button(dash, text="Generate Reports", width=20, command=generate_report).pack(pady=5)
    tk.Button(dash, text="Logout", width=20, command=lambda: [dash.destroy(), main_login()]).pack(pady=5)

    dash.mainloop()


# ---------------- Passenger Registration ----------------
def open_passenger_register():
    login_window.destroy()
    reg_window = tk.Tk()
    reg_window.title("Passenger Registration")
    reg_window.geometry("400x400")

    tk.Label(reg_window, text="Passenger Registration", font=("Arial", 16, "bold")).pack(pady=10)

    tk.Label(reg_window, text="Passenger ID").pack()
    passenger_id_entry = tk.Entry(reg_window)
    passenger_id_entry.pack()

    tk.Label(reg_window, text="Name").pack()
    name_entry = tk.Entry(reg_window)
    name_entry.pack()

    tk.Label(reg_window, text="Password").pack()
    password_entry = tk.Entry(reg_window, show="*")
    password_entry.pack()

    def register_passenger():
        pid = passenger_id_entry.get()
        name = name_entry.get()
        pwd = password_entry.get()

        if pid == "" or name == "" or pwd == "":
            messagebox.showerror("Error", "All fields are required!")
        elif pid in passengers:
            messagebox.showerror("Error", "Passenger ID already exists!")
        else:
            passengers[pid] = {"name": name, "password": pwd}
            messagebox.showinfo("Success", "Registration successful! Please login.")
            reg_window.destroy()
            main_login()

    tk.Button(reg_window, text="Register", command=register_passenger).pack(pady=5)
    tk.Button(reg_window, text="Back to Login", command=lambda: [reg_window.destroy(), main_login()]).pack(pady=5)

    reg_window.mainloop()


# ---------------- Login Window ----------------
def main_login():
    global login_window
    login_window = tk.Tk()
    login_window.title("E-Ticketing Login")
    login_window.geometry("400x400")

    tk.Label(login_window, text="E-Ticketing System", font=("Arial", 16, "bold")).pack(pady=10)

    user_type_var = tk.StringVar(value="Passenger")
    tk.Label(login_window, text="Login as:").pack()
    tk.OptionMenu(login_window, user_type_var, "Passenger", "Admin").pack()

    tk.Label(login_window, text="User ID").pack()
    login_id = tk.Entry(login_window)
    login_id.pack()

    tk.Label(login_window, text="Password").pack()
    login_pwd = tk.Entry(login_window, show="*")
    login_pwd.pack()

    def login_user():
        user_type = user_type_var.get()
        uid = login_id.get()
        pwd = login_pwd.get()

        if user_type == "Passenger":
            if uid in passengers and passengers[uid]["password"] == pwd:
                messagebox.showinfo("Login Success", f"Welcome {passengers[uid]['name']}!")
                login_window.destroy()
                open_passenger_dashboard(uid)
            else:
                messagebox.showerror("Error", "Invalid Passenger ID or Password!")
        elif user_type == "Admin":
            if uid in admins and admins[uid]["password"] == pwd:
                messagebox.showinfo("Login Success", "Welcome Admin!")
                login_window.destroy()
                open_admin_dashboard()
            else:
                messagebox.showerror("Error", "Invalid Admin ID or Password!")

    tk.Button(login_window, text="Login", command=login_user).pack(pady=5)
    tk.Button(login_window, text="Register as Passenger", command=open_passenger_register).pack(pady=5)

    login_window.mainloop()


# ---------------- Start Application ----------------
main_login()

