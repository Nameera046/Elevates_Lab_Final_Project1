import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from analyzer import analyze_password
from generator import generate_wordlist, export_wordlist

class PasswordApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Analyzer & Wordlist Generator")
        self.root.geometry("500x450")
        
        # Notebook for tabs
        notebook = ttk.Notebook(root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Analyzer Tab
        self.analyzer_frame = ttk.Frame(notebook)
        notebook.add(self.analyzer_frame, text='Password Analyzer')
        self.setup_analyzer_tab()
        
        # Generator Tab
        self.generator_frame = ttk.Frame(notebook)
        notebook.add(self.generator_frame, text='Wordlist Generator')
        self.setup_generator_tab()

    def setup_analyzer_tab(self):
        ttk.Label(self.analyzer_frame, text="Enter Password:").pack(pady=(20, 5))
        self.password_entry = ttk.Entry(self.analyzer_frame, width=40, show="*")
        self.password_entry.pack(pady=5)
        
        self.show_password_var = tk.BooleanVar()
        ttk.Checkbutton(self.analyzer_frame, text="Show Password", variable=self.show_password_var, command=self.toggle_password).pack()
        
        ttk.Button(self.analyzer_frame, text="Analyze", command=self.analyze).pack(pady=15)
        
        self.result_text = tk.Text(self.analyzer_frame, height=10, width=55, state='disabled')
        self.result_text.pack(pady=10)

    def toggle_password(self):
        if self.show_password_var.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")

    def analyze(self):
        password = self.password_entry.get()
        if not password:
            messagebox.showwarning("Input Error", "Please enter a password.")
            return
            
        results = analyze_password(password)
        score = results['score']
        
        strengths = {0: "Very Weak", 1: "Weak", 2: "Fair", 3: "Strong", 4: "Very Strong"}
        
        output = f"Score: {score}/4 ({strengths[score]})\n"
        output += f"Estimated Crack Time: {results['crack_time_display']}\n"
        
        if results['feedback'].get('warning'):
            output += f"\nWarning: {results['feedback']['warning']}\n"
        if results['feedback'].get('suggestions'):
            output += f"Suggestions: {', '.join(results['feedback']['suggestions'])}\n"
            
        self.result_text.config(state='normal')
        self.result_text.delete('1.0', tk.END)
        self.result_text.insert(tk.END, output)
        self.result_text.config(state='disabled')

    def setup_generator_tab(self):
        ttk.Label(self.generator_frame, text="Target's Name:").grid(row=0, column=0, padx=10, pady=10, sticky='e')
        self.name_entry = ttk.Entry(self.generator_frame, width=30)
        self.name_entry.grid(row=0, column=1, padx=10, pady=10)
        
        ttk.Label(self.generator_frame, text="Important Date (e.g. 1990):").grid(row=1, column=0, padx=10, pady=10, sticky='e')
        self.date_entry = ttk.Entry(self.generator_frame, width=30)
        self.date_entry.grid(row=1, column=1, padx=10, pady=10)
        
        ttk.Label(self.generator_frame, text="Pet Name:").grid(row=2, column=0, padx=10, pady=10, sticky='e')
        self.pet_entry = ttk.Entry(self.generator_frame, width=30)
        self.pet_entry.grid(row=2, column=1, padx=10, pady=10)
        
        ttk.Button(self.generator_frame, text="Generate Wordlist", command=self.generate).grid(row=3, column=0, columnspan=2, pady=20)
        
        self.gen_status_label = ttk.Label(self.generator_frame, text="")
        self.gen_status_label.grid(row=4, column=0, columnspan=2)

    def generate(self):
        name = self.name_entry.get()
        date = self.date_entry.get()
        pet = self.pet_entry.get()
        
        if not (name or date or pet):
            messagebox.showwarning("Input Error", "Please provide at least one input.")
            return

        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
            title="Save Wordlist As"
        )
        
        if not filepath:
            return
            
        self.gen_status_label.config(text="Generating... Please wait.", foreground="blue")
        self.root.update()
        
        try:
            wordlist = generate_wordlist(name=name, date=date, pet=pet)
            export_wordlist(wordlist, filepath)
            self.gen_status_label.config(text=f"Success! {len(wordlist)} words saved.", foreground="green")
            messagebox.showinfo("Success", f"Wordlist generated successfully!\nGenerated {len(wordlist)} variations.\nSaved to:\n{filepath}")
        except Exception as e:
            self.gen_status_label.config(text="Generation failed.", foreground="red")
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")

def main():
    root = tk.Tk()
    app = PasswordApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
