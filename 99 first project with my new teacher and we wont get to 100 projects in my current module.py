from tkinter import tk
from tkinter import ttk, messagebox

class Restaurantordermanagement:
    def __init__(self, root):
        self.root()
        self.root.title('Restaurant Management system')
        self.menu_items = {'Fruit meal':2, 'Lunch meal':2, 'Burger meal':3, 'Pizza meal':4, 'Cheeseburger':2.5, 'Drinks':1}
        self.exchange_rate = 82
        self.setup_background(root)
        frame = ttk.Frame(root)
        frame.place(frame.place(relex=0.5, reley=0.5, anchor=tk.Center))
        ttk.Label(frame, text='Restaurant Order Mangement', font=('Arial', 20, 'bold'), .grid(row=0,columnspan=3, padx=10, pady=10))
        self.menu_label = {}
        self.menu_quantities = {}

        for i, (item,price) in enumerate(self.menu_items.items(), start=1):
            Label = ttk.Label(frame, text=f'{Items}(${Price})', font=('Arial', 12)):
                Label.grid(row=i, column=0, padx=10, pady=5)
                self.menu_labels[Item] = label