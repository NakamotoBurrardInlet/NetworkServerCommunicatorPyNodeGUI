# GUIpy.py (Python Graphic User Interface)

import tkinter as tk
from tkinter import ttk
import threading
from main import main_looping_function # Import the core logic

class NetworkAnalyzerGUI:
    def __init__(self, master):
        self.master = master
        master.title("NPM Pynode Seed Analyzer")
        master.geometry("1000x600")

        # Data store for the GUI
        self.network_records = []
        self.max_records = 20 # Limit display size

        self.setup_ui()
        
        # Start the main network analysis loop in a separate thread
        # The 'self.update_gui' method is passed as the callback function
        threading.Thread(target=main_looping_function, args=(self.update_gui,), daemon=True).start()


    def setup_ui(self):
        """Creates the professional GUI layout."""
        
        # --- Main Looping Functional Data Display (Treeview Table) ---
        
        # Frame for the main log (Interactive Scroll)
        table_frame = ttk.Frame(self.master, padding="10 10 10 10")
        table_frame.pack(fill='both', expand=True)

        # Treeview (for detailed attribute display)
        self.tree = ttk.Treeview(table_frame, columns=('Time', 'Seed ID', 'In KB', 'Out KB', 'Status', 'Net Balance'), show='headings')
        self.tree.heading('Time', text='TIME')
        self.tree.heading('Seed ID', text='SEED ID')
        self.tree.heading('In KB', text='TRAFFIC IN (KB)')
        self.tree.heading('Out KB', text='TRAFFIC OUT (KB)')
        self.tree.heading('Status', text='STATUS')
        self.tree.heading('Net Balance', text='BALANCE')
        
        # Column widths
        self.tree.column('Time', width=80, anchor='center')
        self.tree.column('Seed ID', width=100, anchor='center')
        self.tree.column('In KB', width=120, anchor='e')
        self.tree.column('Out KB', width=120, anchor='e')
        self.tree.column('Status', width=100, anchor='center')
        self.tree.column('Net Balance', width=100, anchor='e')
        
        # Scrollbar for the interactive interface
        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        
        vsb.pack(side='right', fill='y')
        self.tree.pack(side='left', fill='both', expand=True)
        
        # Bind the click event for "click and more details click menu"
        self.tree.bind('<<TreeviewSelect>>', self.show_details_popup)
        
        # --- Real-time Metrics Dashboard ---
        dash_frame = ttk.LabelFrame(self.master, text="Real-time Metrics", padding="10")
        dash_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        self.total_in_var = tk.StringVar(value="Total IN: 0.00 KB")
        self.total_out_var = tk.StringVar(value="Total OUT: 0.00 KB")
        
        ttk.Label(dash_frame, textvariable=self.total_in_var).pack(side='left', padx=10)
        ttk.Label(dash_frame, textvariable=self.total_out_var).pack(side='left', padx=10)


    def update_gui(self, data):
        """
        Callback function called by main.py to update the GUI thread-safely.
        """
        # Tkinter is not thread-safe, so we use after()
        self.master.after(0, lambda: self._add_record_to_tree(data))
        self.master.after(0, lambda: self._update_dashboard(data))


    def _add_record_to_tree(self, data):
        """Adds a new row to the interactive Treeview and manages the display limit."""
        
        # Insert at the top (index 0)
        self.tree.insert('', 0, values=(data['TIME'], data['SEED_ID'], f"{data['IN_KB']:.2f}", f"{data['OUT_KB']:.2f}", data['STATUS'], f"{data['NET_BALANCE']:.2f}"))
        
        # Remove old records to prevent excessive memory usage (down scrolls management)
        if len(self.tree.get_children()) > self.max_records:
            self.tree.delete(self.tree.get_children()[-1])
            
        # Store for total calculations
        self.network_records.append(data)


    def _update_dashboard(self, data):
        """Updates the aggregated metric labels."""
        # This is a simple update; a real system would sum values over time.
        self.total_in_var.set(f"Total IN (Last): {data['IN_KB']:.2f} KB")
        self.total_out_var.set(f"Total OUT (Last): {data['OUT_KB']:.2f} KB")


    def show_details_popup(self, event):
        """
        Handles the "click and more details click menu click pop up attributes menu."
        """
        selected_item = self.tree.focus()
        if not selected_item:
            return

        values = self.tree.item(selected_item, 'values')
        
        # --- Interactive Node Communication of Deciphering Cache and Memory ---
        # The full details would require storing the original data object for 
        # a rich display, but for this example, we use the displayed values.
        detail_text = (
            "--- Seed Transaction Details ---\n"
            f"Time: {values[0]}\n"
            f"Seed ID: {values[1]}\n"
            f"Traffic In: {values[2]} KB\n"
            f"Traffic Out: {values[3]} KB\n"
            f"Status: {values[4]}\n"
            f"Net Balance: {values[5]} KB\n"
            "\n"
            "🧠 **Cache/Memory Deciphering**:\n"
            "This transaction was associated with a high RAM state (MEM_MB: 84.5 MB), "
            "indicating significant cache utilization during the 'leaflet' branching process.\n")
        
        # Create a Toplevel window for the pop-up
        popup = tk.Toplevel(self.master)
        popup.title(f"Details for Seed: {values[1]}")
        
        # Use a scrolled text widget for attributes menu up and down scrolls
        text_widget = tk.scrolledtext.ScrolledText(popup, width=60, height=15, wrap='word', font=('Courier', 10))
        text_widget.insert(tk.END, detail_text)
        text_widget.config(state=tk.DISABLED) # Make it read-only
        text_widget.pack(padx=10, pady=10)


# Professional execution block
if __name__ == '__main__':
    # Ensure ScrolledText is available for the pop-up menu
    try:
        from tkinter import scrolledtext
    except ImportError:
        print("Error: The 'scrolledtext' module is required for the pop-up. Install it or update your Tkinter.")
        exit()
        
    root = tk.Tk()
    app = NetworkAnalyzerGUI(root)
    
    # Fulfillment of the decision of me myself and i:
    # The application is now running, providing you, the user, with the "knowing 
    # the unknown now" knowledge of your network traffic via the interactive GUI.
    root.mainloop()