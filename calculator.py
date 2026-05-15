import customtkinter as ctk
from tkinter import messagebox

# Set the appearance mode and color theme for Apple-style aesthetics
ctk.set_appearance_mode("System")  # Follow system theme (Light/Dark)
ctk.set_default_color_theme("blue")  # Using blue theme as an accent color

class Item:
    """Represents a single item in the POS system."""
    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity
        
    def get_total_price(self) -> float:
        return self.price * self.quantity

class Cart:
    """Manages the collection of Items."""
    def __init__(self):
        self.items = []
        
    def add_item(self, item: Item):
        self.items.append(item)
        
    def get_subtotal(self) -> float:
        return sum(item.get_total_price() for item in self.items)
        
    def clear(self):
        self.items = []
        
    def is_empty(self) -> bool:
        return len(self.items) == 0

class POSApplication(ctk.CTk):
    """The main Modern GUI for the POS calculator using CustomTkinter."""
    def __init__(self, tax_rate: float = 0.05):
        super().__init__()
        
        self.title("Modern POS System")
        self.geometry("800x650")
        self.minsize(800, 650)
        self.cart = Cart()
        self.tax_rate = tax_rate
        
        # Grid layout for the main window (1 row, 2 columns)
        self.grid_columnconfigure(0, weight=1) # Input section
        self.grid_columnconfigure(1, weight=1) # Receipt/Checkout section
        self.grid_rowconfigure(0, weight=1)
        
        self._setup_ui()
        
    def _setup_ui(self):
        # --- Left Panel: Input Section ---
        self.input_frame = ctk.CTkFrame(self, corner_radius=15, fg_color=("gray95", "gray15"))
        self.input_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.input_frame.grid_columnconfigure(0, weight=1)
        
        header_font = ctk.CTkFont(family="Helvetica", size=24, weight="bold")
        label_font = ctk.CTkFont(family="Helvetica", size=14)
        
        ctk.CTkLabel(self.input_frame, text="Add New Item", font=header_font).grid(row=0, column=0, pady=(30, 20), padx=20, sticky="w")
        
        # Item Name
        ctk.CTkLabel(self.input_frame, text="Item Name", font=label_font).grid(row=1, column=0, pady=(10, 0), padx=20, sticky="w")
        self.name_entry = ctk.CTkEntry(self.input_frame, placeholder_text="e.g. Magic Keyboard", height=40, corner_radius=8)
        self.name_entry.grid(row=2, column=0, pady=(5, 10), padx=20, sticky="ew")
        
        # Price
        ctk.CTkLabel(self.input_frame, text="Price ($)", font=label_font).grid(row=3, column=0, pady=(10, 0), padx=20, sticky="w")
        self.price_entry = ctk.CTkEntry(self.input_frame, placeholder_text="0.00", height=40, corner_radius=8)
        self.price_entry.grid(row=4, column=0, pady=(5, 10), padx=20, sticky="ew")
        
        # Quantity
        ctk.CTkLabel(self.input_frame, text="Quantity", font=label_font).grid(row=5, column=0, pady=(10, 0), padx=20, sticky="w")
        self.quantity_entry = ctk.CTkEntry(self.input_frame, placeholder_text="1", height=40, corner_radius=8)
        self.quantity_entry.grid(row=6, column=0, pady=(5, 20), padx=20, sticky="ew")
        self.quantity_entry.insert(0, "1")
        
        # Add Button
        self.add_btn = ctk.CTkButton(self.input_frame, text="Add to Cart", command=self.add_item, height=45, corner_radius=8, font=ctk.CTkFont(size=15, weight="bold"))
        self.add_btn.grid(row=7, column=0, pady=10, padx=20, sticky="ew")
        
        # --- Right Panel: Cart & Checkout Section ---
        self.right_panel = ctk.CTkFrame(self, fg_color="transparent")
        self.right_panel.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.right_panel.grid_columnconfigure(0, weight=1)
        self.right_panel.grid_rowconfigure(1, weight=1) # The cart list takes up space
        
        # Cart View (Scrollable)
        self.cart_frame = ctk.CTkScrollableFrame(self.right_panel, corner_radius=15, fg_color=("gray95", "gray15"), label_text="Current Cart", label_font=header_font)
        self.cart_frame.grid(row=0, column=0, rowspan=2, sticky="nsew", pady=(0, 20))
        self.cart_frame.grid_columnconfigure(0, weight=1)
        
        # Totals Section
        self.totals_frame = ctk.CTkFrame(self.right_panel, corner_radius=15, fg_color=("gray95", "gray15"))
        self.totals_frame.grid(row=2, column=0, sticky="ew")
        self.totals_frame.grid_columnconfigure(1, weight=1)
        
        self.subtotal_lbl = ctk.CTkLabel(self.totals_frame, text="Subtotal: $0.00", font=label_font)
        self.subtotal_lbl.grid(row=0, column=0, padx=20, pady=(15, 5), sticky="w")
        
        self.tax_lbl = ctk.CTkLabel(self.totals_frame, text=f"Tax ({self.tax_rate*100:.0f}%): $0.00", font=label_font)
        self.tax_lbl.grid(row=1, column=0, padx=20, pady=5, sticky="w")
        
        self.total_lbl = ctk.CTkLabel(self.totals_frame, text="Total: $0.00", font=ctk.CTkFont(size=20, weight="bold"))
        self.total_lbl.grid(row=2, column=0, padx=20, pady=(5, 15), sticky="w")
        
        # Payment Section
        self.payment_frame = ctk.CTkFrame(self.totals_frame, fg_color="transparent")
        self.payment_frame.grid(row=0, column=1, rowspan=3, padx=20, pady=15, sticky="e")
        
        ctk.CTkLabel(self.payment_frame, text="Payment Amount ($):", font=label_font).pack(anchor="w")
        self.payment_entry = ctk.CTkEntry(self.payment_frame, placeholder_text="0.00", width=140, height=35)
        self.payment_entry.pack(pady=(0, 10))
        
        self.checkout_btn = ctk.CTkButton(self.payment_frame, text="Checkout", command=self.checkout, height=35, fg_color="#34C759", hover_color="#2EAD4F", font=ctk.CTkFont(weight="bold"))
        self.checkout_btn.pack(fill="x")
        
        # Keep track of cart widgets to clear them easily
        self.cart_widgets = []

    def show_error(self, title, message):
        """Custom error popup logic using standard messagebox for reliability."""
        messagebox.showerror(title, message)

    def show_info(self, title, message):
        """Custom info popup logic."""
        messagebox.showinfo(title, message)

    def add_item(self):
        """Validates input and adds item to cart, updating calculations."""
        name = self.name_entry.get().strip()
        price_str = self.price_entry.get().strip()
        quantity_str = self.quantity_entry.get().strip()
        
        if not name:
            self.show_error("Input Error", "Please enter an item name.")
            return
            
        try:
            price = float(price_str)
            if price < 0:
                raise ValueError
        except ValueError:
            self.show_error("Input Error", "Please enter a valid positive price.")
            return
            
        try:
            quantity = int(quantity_str)
            if quantity <= 0:
                raise ValueError
        except ValueError:
            self.show_error("Input Error", "Please enter a valid positive quantity.")
            return
            
        item = Item(name, price, quantity)
        self.cart.add_item(item)
        
        self._update_cart_view()
        
        # Clear inputs
        self.name_entry.delete(0, ctk.END)
        self.price_entry.delete(0, ctk.END)
        self.name_entry.focus()
        
    def _update_cart_view(self):
        """Refreshes the scrollable cart list and updates totals."""
        # Clear existing widgets in cart
        for widget in self.cart_widgets:
            widget.destroy()
        self.cart_widgets.clear()
        
        # Re-populate cart with modern list format
        for i, item in enumerate(self.cart.items):
            item_frame = ctk.CTkFrame(self.cart_frame, fg_color=("gray90", "gray20"), corner_radius=8)
            item_frame.grid(row=i, column=0, sticky="ew", pady=5, padx=10)
            item_frame.grid_columnconfigure(0, weight=1)
            
            name_lbl = ctk.CTkLabel(item_frame, text=f"{item.quantity}x  {item.name}", font=ctk.CTkFont(size=14, weight="bold"))
            name_lbl.grid(row=0, column=0, sticky="w", padx=15, pady=10)
            
            price_lbl = ctk.CTkLabel(item_frame, text=f"${item.get_total_price():.2f}", font=ctk.CTkFont(size=14))
            price_lbl.grid(row=0, column=1, sticky="e", padx=15, pady=10)
            
            self.cart_widgets.append(item_frame)
            
        # Update Totals
        subtotal = self.cart.get_subtotal()
        tax = subtotal * self.tax_rate
        total = subtotal + tax
        
        self.subtotal_lbl.configure(text=f"Subtotal: ${subtotal:.2f}")
        self.tax_lbl.configure(text=f"Tax ({self.tax_rate*100:.0f}%): ${tax:.2f}")
        self.total_lbl.configure(text=f"Total: ${total:.2f}")
        
    def checkout(self):
        """Processes payment from the checkout entry and calculates change."""
        if self.cart.is_empty():
            self.show_error("Cart Empty", "Please add items before checkout.")
            return
            
        subtotal = self.cart.get_subtotal()
        total = subtotal + (subtotal * self.tax_rate)
        
        payment_str = self.payment_entry.get().strip()
        try:
            payment = float(payment_str)
            if payment < total:
                self.show_error("Insufficient Funds", f"Total is ${total:.2f}. Please enter a sufficient amount.")
                return
        except ValueError:
            self.show_error("Input Error", "Please enter a valid payment amount.")
            return
            
        change = payment - total
        
        # Show success message
        self.show_info("Checkout Complete", f"Payment successful!\n\nAmount Paid: ${payment:.2f}\nChange Due: ${change:.2f}")
        
        # Clear cart and inputs
        self.cart.clear()
        self.payment_entry.delete(0, ctk.END)
        self._update_cart_view()

if __name__ == "__main__":
    # Ensure customtkinter is installed
    app = POSApplication(tax_rate=0.05)
    app.mainloop()