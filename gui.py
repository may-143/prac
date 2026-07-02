import tkinter as tk
from tkinter import messagebox
from tkinter import ttk 
import subprocess
import platform

# --- Color Theme ---
BG_COLOR = "#1a1c23"       
PANEL_COLOR = "#252836"    
TEXT_COLOR = "#ffffff"     
ACCENT_COLOR = "#3498db"   
CELL_BG = "#2d3240"        

class BankersApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Banker's Algorithm Simulator")
        self.root.geometry("1000x780")
        self.root.configure(bg=BG_COLOR)
        
        self.ava_cells = []
        self.max_cells = []
        self.aloc_cells = []
        self.req_cells = [] 
        
        self.build_ui()

    def build_ui(self):
        top_bar = tk.Frame(self.root, bg=PANEL_COLOR, pady=10, padx=20)
        top_bar.pack(fill="x", side="top")
        tk.Label(top_bar, text="Banker's Algorithm Dashboard", fg=TEXT_COLOR, bg=PANEL_COLOR, font=("Arial", 16, "bold")).pack(side="left")
        
        self.main_content = tk.Frame(self.root, bg=BG_COLOR)
        self.main_content.pack(fill="both", expand=True, padx=20, pady=20)
        
        self.left_col = tk.Frame(self.main_content, bg=BG_COLOR)
        self.left_col.grid(row=0, column=0, sticky="nw", padx=(0, 20))
        
        self.mid_col = tk.Frame(self.main_content, bg=BG_COLOR)
        self.mid_col.grid(row=0, column=1, sticky="nw", padx=(0, 20))
        
        self.right_col = tk.Frame(self.main_content, bg=BG_COLOR)
        self.right_col.grid(row=0, column=2, sticky="nw")
        
        self.build_config_panel()
        self.build_log_panel()

    def build_config_panel(self):
        config_frame = tk.LabelFrame(self.left_col, text=" System Configuration ", bg=PANEL_COLOR, fg=TEXT_COLOR, padx=15, pady=15)
        config_frame.pack(fill="x", pady=(0, 20))
        
        tk.Label(config_frame, text="Processes (np):", bg=PANEL_COLOR, fg=TEXT_COLOR).grid(row=0, column=0, sticky="w", pady=5)
        self.entry_np = tk.Entry(config_frame, width=10, bg=CELL_BG, fg=TEXT_COLOR, insertbackground=TEXT_COLOR)
        self.entry_np.insert(0, "5") 
        self.entry_np.grid(row=0, column=1, pady=5, padx=5)
        
        tk.Label(config_frame, text="Resources (nr):", bg=PANEL_COLOR, fg=TEXT_COLOR).grid(row=1, column=0, sticky="w", pady=5)
        self.entry_nr = tk.Entry(config_frame, width=10, bg=CELL_BG, fg=TEXT_COLOR, insertbackground=TEXT_COLOR)
        self.entry_nr.insert(0, "3") 
        self.entry_nr.grid(row=1, column=1, pady=5, padx=5)
        
        btn_init = tk.Button(config_frame, text="Initialize System Grids", command=self.generate_grids, bg=CELL_BG, fg=TEXT_COLOR)
        btn_init.grid(row=2, column=0, columnspan=2, pady=10, sticky="we")

        self.ava_frame = tk.LabelFrame(self.left_col, text=" Available Resources ", bg=PANEL_COLOR, fg=TEXT_COLOR, padx=15, pady=15)
        self.ava_frame.pack(fill="x")

        self.aloc_frame = tk.LabelFrame(self.mid_col, text=" Allocation Matrix ", bg=PANEL_COLOR, fg=TEXT_COLOR, padx=15, pady=15)
        self.aloc_frame.pack(fill="x", pady=(0, 20))
        
        self.max_frame = tk.LabelFrame(self.mid_col, text=" Max Matrix ", bg=PANEL_COLOR, fg=TEXT_COLOR, padx=15, pady=15)
        self.max_frame.pack(fill="x")

    def build_log_panel(self):
        # The Resource Request Section
        self.req_frame = tk.LabelFrame(self.right_col, text=" Additional Resource Request ", bg=PANEL_COLOR, fg=TEXT_COLOR, padx=10, pady=10)
        self.req_frame.pack(fill="x", pady=(0, 20))
        
        req_top = tk.Frame(self.req_frame, bg=PANEL_COLOR)
        req_top.pack(fill="x", pady=5)
        tk.Label(req_top, text="Process Index:", bg=PANEL_COLOR, fg=TEXT_COLOR).pack(side="left")
        
        self.req_process_var = tk.StringVar()
        self.req_dropdown = ttk.Combobox(req_top, textvariable=self.req_process_var, width=5, state="readonly")
        self.req_dropdown.pack(side="left", padx=5)
        
        self.req_cells_frame = tk.Frame(self.req_frame, bg=PANEL_COLOR)
        self.req_cells_frame.pack(fill="x", pady=10)
        
        # ONE UNIFIED RUN BUTTON
        btn_run = tk.Button(self.right_col, text="Run Entire Program", command=self.run_cpp_program, bg=ACCENT_COLOR, fg=TEXT_COLOR, font=("Arial", 12, "bold"), pady=15)
        btn_run.pack(fill="x", pady=(0, 20))

        # Log Window
        log_frame = tk.LabelFrame(self.right_col, text=" Execution Log ", bg=PANEL_COLOR, fg=TEXT_COLOR, padx=10, pady=10)
        log_frame.pack(fill="both", expand=True)
        
        self.text_output = tk.Text(log_frame, height=18, width=40, bg="#111217", fg="#4CAF50", state=tk.DISABLED, font=("Consolas", 10))
        self.text_output.pack(fill="both", expand=True)

    def generate_grids(self):
        try:
            np = int(self.entry_np.get())
            nr = int(self.entry_nr.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter valid integers.")
            return

        for widget in self.ava_frame.winfo_children(): widget.destroy()
        for widget in self.aloc_frame.winfo_children(): widget.destroy()
        for widget in self.max_frame.winfo_children(): widget.destroy()
        
        self.ava_cells.clear()
        self.max_cells.clear()
        self.aloc_cells.clear()

        for r in range(nr):
            tk.Label(self.ava_frame, text=chr(65+r), bg=PANEL_COLOR, fg=TEXT_COLOR).grid(row=0, column=r, padx=2)
            cell = tk.Entry(self.ava_frame, width=5, bg=CELL_BG, fg=TEXT_COLOR, justify="center", insertbackground=TEXT_COLOR)
            cell.grid(row=1, column=r, padx=2, pady=2)
            self.ava_cells.append(cell)

        self._build_matrix_grid(self.aloc_frame, np, nr, self.aloc_cells)
        self._build_matrix_grid(self.max_frame, np, nr, self.max_cells)
        
        self.req_dropdown['values'] = [f"{i}" for i in range(np)] # Changed to match your integer index
        if np > 0: self.req_dropdown.set("0")

        for widget in self.req_cells_frame.winfo_children(): widget.destroy()
        self.req_cells.clear()

        tk.Label(self.req_cells_frame, text="Request:", bg=PANEL_COLOR, fg=TEXT_COLOR).grid(row=0, column=0, rowspan=2, padx=(0, 5))
        for r in range(nr):
            tk.Label(self.req_cells_frame, text=chr(65+r), bg=PANEL_COLOR, fg=TEXT_COLOR).grid(row=0, column=r+1)
            cell = tk.Entry(self.req_cells_frame, width=5, bg=CELL_BG, fg=TEXT_COLOR, justify="center", insertbackground=TEXT_COLOR)
            cell.grid(row=1, column=r+1, padx=2, pady=2)
            self.req_cells.append(cell)

        self.log_message(f"System initialized: {np} processes, {nr} resources.")

    def _build_matrix_grid(self, parent_frame, np, nr, storage_list):
        for r in range(nr):
            tk.Label(parent_frame, text=chr(65+r), bg=PANEL_COLOR, fg=TEXT_COLOR).grid(row=0, column=r+1)
        for p in range(np):
            tk.Label(parent_frame, text=f"P{p}", bg=PANEL_COLOR, fg=TEXT_COLOR).grid(row=p+1, column=0, padx=(0, 10))
            row_cells = []
            for r in range(nr):
                cell = tk.Entry(parent_frame, width=5, bg=CELL_BG, fg=TEXT_COLOR, justify="center", insertbackground=TEXT_COLOR)
                cell.grid(row=p+1, column=r+1, padx=2, pady=2)
                row_cells.append(cell)
            storage_list.append(row_cells)

    def log_message(self, message):
        self.text_output.config(state=tk.NORMAL)
        self.text_output.insert(tk.END, message + "\n")
        self.text_output.see(tk.END) 
        self.text_output.config(state=tk.DISABLED)

    def run_cpp_program(self):
        if not self.ava_cells or not self.req_cells:
            messagebox.showerror("Error", "Please initialize the system grids first!")
            return

        self.text_output.config(state=tk.NORMAL)
        self.text_output.delete("1.0", tk.END) 
        
        np_val = self.entry_np.get()
        nr_val = self.entry_nr.get()

        try:
            # 1. Grab Base Matrices
            ava_list = [cell.get().strip() for cell in self.ava_cells]
            max_list = [cell.get().strip() for row in self.max_cells for cell in row]
            aloc_list = [cell.get().strip() for row in self.aloc_cells for cell in row]
            
            # 2. Grab Request Data
            p_index = self.req_process_var.get()
            req_list = [cell.get().strip() for cell in self.req_cells]

            if "" in ava_list or "" in max_list or "" in aloc_list or "" in req_list:
                self.log_message("GUI ERROR: One or more grid cells are empty!")
                self.text_output.config(state=tk.DISABLED)
                return
                
            ava_val = " ".join(ava_list)
            max_val = "\n".join([" ".join([cell.get().strip() for cell in row]) for row in self.max_cells])
            aloc_val = "\n".join([" ".join([cell.get().strip() for cell in row]) for row in self.aloc_cells])
            req_vals = " ".join(req_list)
                
        except Exception:
            self.log_message("GUI ERROR: Could not read grid data.")
            self.text_output.config(state=tk.DISABLED)
            return

        # THIS MATCHES YOUR C++ CIN SEQUENCE EXACTLY
        input_data = f"{np_val} {nr_val}\n{ava_val}\n{max_val}\n{aloc_val}\n{p_index}\n{req_vals}\n"

        exe_name = "BankersAlgo.exe" if platform.system() == "Windows" else "./BankersAlgo"

        try:
            process = subprocess.Popen([exe_name], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            self.log_message("Running C++ Program...")
            self.log_message("-" * 40)
            
            output, errors = process.communicate(input=input_data, timeout=2.0)
            
            self.log_message(output.strip())
            if errors: self.log_message("\nC++ ERRORS:\n" + errors)
                
        except subprocess.TimeoutExpired:
            process.kill()
            self.log_message("FATAL ERROR: C++ program hit an infinite loop (deadlock) and was terminated.")
            self.log_message("Did you remember to add the deadlock fix to your C++ while loop?")
        except FileNotFoundError:
            self.log_message(f"ERROR: Could not find '{exe_name}'!")
            
        self.text_output.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = BankersApp(root)
    root.mainloop()