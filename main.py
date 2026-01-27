import customtkinter as ctk  # Import CustomTkinter for modern Tkinter UI
from tkinter import messagebox  # Import messagebox for popup messages
from database import initialize_db, add_medicine, fetch_medicine  # Import database functions

# Set the visual style
ctk.set_appearance_mode("dark")  # Dark mode for the app
ctk.set_default_color_theme("blue")  # Blue theme for buttons and accents

class PharmacyApp(ctk.CTk):  # Main application class inheriting from CTk
    def __init__(self):
        super().__init__()  # Initialize parent class
        
        self.title("PharmaCare Management System abdullah")  # Set window title
        self.geometry("1000x500")  # Set window size
        initialize_db()  # Initialize database (create tables if not exist)

        # UI Layout - Sidebar
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)  # Sidebar frame
        self.sidebar.pack(side="left", fill="y")  # Pack to left, fill vertically
        
        self.logo_label = ctk.CTkLabel(self.sidebar, text="PHARMACARE", font=ctk.CTkFont(size=20, weight="bold"))  # App logo/title
        self.logo_label.pack(pady=20)  # Add padding around label

        # UI Layout - Input Area
        self.main_frame = ctk.CTkFrame(self)  # Main frame for input fields
        self.main_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)  # Pack with padding

        # Input fields for medicine details
        self.name_entry = ctk.CTkEntry(self.main_frame, placeholder_text="Medicine Name")  # Name input
        self.name_entry.pack(pady=10, padx=20, fill="x")  # Fill horizontally

        self.cat_entry = ctk.CTkEntry(self.main_frame, placeholder_text="Category (e.g. Antibiotic)")  # Category input
        self.cat_entry.pack(pady=10, padx=20, fill="x")

        self.qty_entry = ctk.CTkEntry(self.main_frame, placeholder_text="Quantity")  # Quantity input
        self.qty_entry.pack(pady=10, padx=20, fill="x")

        self.price_entry = ctk.CTkEntry(self.main_frame, placeholder_text="Price")  # Price input
        self.price_entry.pack(pady=10, padx=20, fill="x")

        # Buttons
        self.save_btn = ctk.CTkButton(self.main_frame, text="Add to Inventory", command=self.save_data)  # Save button
        self.save_btn.pack(pady=20)

        self.view_btn = ctk.CTkButton(self.main_frame, text="View Stock", fg_color="transparent", border_width=2, command=self.show_stock)  # View stock button
        self.view_btn.pack(pady=5)

    def save_data(self):  # Save input to database
        name = self.name_entry.get()  # Get medicine name
        cat = self.cat_entry.get()  # Get category
        qty = self.qty_entry.get()  # Get quantity
        price = self.price_entry.get()  # Get price

        if name and qty and price:  # Check required fields
            add_medicine(name, cat, int(qty), float(price))  # Add to DB
            messagebox.showinfo("Success", f"{name} added to database!")  # Success popup
            self.clear_entries()  # Clear input fields
        else:
            messagebox.showwarning("Error", "Please fill all required fields")  # Warning if missing input

    def clear_entries(self):  # Clear all input fields
        self.name_entry.delete(0, 'end')  # Clear name
        self.cat_entry.delete(0, 'end')  # Clear category
        self.qty_entry.delete(0, 'end')  # Clear quantity
        self.price_entry.delete(0, 'end')  # Clear price

    def show_stock(self):  # Show current stock in a new window
        data = fetch_medicine()  # Fetch all medicines from DB
        stock_window = ctk.CTkToplevel(self)  # Create new top-level window
        stock_window.title("Current Inventory")  # Set window title
        stock_window.geometry("400x400")  # Set window size
        
        for item in data:  # Loop through each medicine
            label = ctk.CTkLabel(stock_window, text=f"ID: {item[0]} | {item[1]} | Qty: {item[3]} | ${item[4]}")  # Create label with details
            label.pack(pady=2)  # Pack with small vertical padding

if __name__ == "__main__":  # Run app if script executed directly
    app = PharmacyApp()  # Create app instance
    app.mainloop()  # Start main loop
