# GUI_OPTIMAL.py
"""
Εφαρμογή Tkinter για Compute/Verify hash με γραφικό περιβάλλον.
"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import hashlib
import hmac
import os

from Ask12814 import calculate_file_hash, secure_hash_compare

class IntegrityApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Έλεγχος Ακεραιότητας Αρχείων")
        # Κεντράρισμα παραθύρου στην οθόνη
        win_w, win_h = 500, 450
        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()
        x = (screen_w - win_w) // 2
        y = (screen_h - win_h) // 2
        self.geometry(f"{win_w}x{win_h}+{x}+{y}")
        self.resizable(False, False)  # Απενεργοποίηση αλλαγής μεγέθους

        # Στυλ γραφικών στοιχείων
        style = ttk.Style(self)
        style.configure('TButton', font=('Arial', 12, 'bold'), padding=8)
        style.configure('TLabel', font=('Arial', 12))
        style.configure('TEntry', font=('Arial', 12))
        style.configure('TMenubutton', font=('Arial', 12))

        # Χάρτης επιλογής αλγορίθμων για τη διεπαφή
        self.alg_map = {
            'MD5': 'md5',
            'SHA-1': 'sha1',
            'SHA-256': 'sha256',
            'SHA3-256': 'sha3_256'
        }

        # Διαμόρφωση στοιχείων GUI
        ttk.Label(self, text="Επιλέξτε αρχείο :").pack(pady=(15,5))
        file_frame = ttk.Frame(self)
        file_frame.pack()
        self.file_var = tk.StringVar()
        ttk.Entry(file_frame, textvariable=self.file_var, width=40).pack(side=tk.LEFT)
        ttk.Button(file_frame, text="Browse...", command=self.browse_file).pack(side=tk.LEFT, padx=10)

        ttk.Label(self, text="Επιλέξτε αλγόριθμο :").pack(pady=(15,5))
        self.algorithm = tk.StringVar(value='SHA-256')
        ttk.OptionMenu(self, self.algorithm, 'SHA-256', *self.alg_map.keys()).pack()

        ttk.Label(self, text="Αναμενόμενη hash (για Verify) :").pack(pady=(15,5))
        self.expected_var = tk.StringVar()
        entry_expected = ttk.Entry(self, textvariable=self.expected_var, width=50)
        entry_expected.pack()
        # Context menu για εύκολη επικόλληση
        entry_expected.bind('<Button-3>', lambda e: self.show_edit_menu(e, entry_expected))
        entry_expected.bind('<Control-v>', lambda e: entry_expected.event_generate('<<Paste>>'))

        # Buttons Compute & Verify
        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=(15,10))
        self.compute_btn = ttk.Button(btn_frame, text="Compute", command=self.compute_hash)
        self.compute_btn.pack(side=tk.LEFT, padx=15)
        self.verify_btn = ttk.Button(btn_frame, text="Verify", command=self.verify_hash)
        self.verify_btn.pack(side=tk.LEFT, padx=15)

        # Περιοχή αποτελεσμάτων μόνο για ανάγνωση (selection & copy)
        ttk.Label(self, text="Αποτέλεσμα (επιλέξτε κείμενο για αντιγραφή) :").pack(pady=(10,5))
        self.result_text = tk.Text(self, height=5, font=('Arial', 12), wrap='word', bd=1, relief='solid')
        self.result_text.pack(fill=tk.X, padx=20)
        self.result_text.bind('<Key>', lambda e: 'break')
        self.result_text.bind('<Button-3>', self.show_copy_menu)

    def browse_file(self):
        """Επιτρέπει στον χρήστη να επιλέξει αρχείο μέσω διαλόγου"""
        file = filedialog.askopenfilename()
        if file:
            self.file_var.set(file)

    def compute_hash(self):
        """Υπολογίζει και εμφανίζει hash του επιλεγμένου αρχείου"""
        path = self.file_var.get()
        alg_name = self.algorithm.get()
        alg = self.alg_map.get(alg_name)
        if not os.path.isfile(path):
            messagebox.showerror("Error", "Το αρχείο δεν βρέθηκε.")
            return
        try:
            h = calculate_file_hash(path, alg)
            self.show_result(f"Hash ({alg_name}): {h}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def verify_hash(self):
        """Επαληθεύει αν το hash του αρχείου ταιριάζει με την αναμενόμενη τιμή"""
        path = self.file_var.get()
        alg_name = self.algorithm.get()
        alg = self.alg_map.get(alg_name)
        expected = self.expected_var.get().strip().lower()
        if not os.path.isfile(path):
            messagebox.showerror("Error", "Το αρχείο δεν βρέθηκε.")
            return
        if not expected:
            messagebox.showerror("Error", "Παρακαλώ εισάγετε αναμενόμενη hash.")
            return
        try:
            computed = calculate_file_hash(path, alg)
            if secure_hash_compare(computed, expected):
                self.show_result(f"Integrity OK!\nHash ({alg_name}): {computed}")
            else:
                self.show_result(
                    f"Verification Failed!\nExpected ({alg_name}): {expected}\nComputed ({alg_name}): {computed}"
                )
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def show_result(self, text):
        """Εμφανίζει το αποτέλεσμα στο πλαίσιο κειμένου"""
        self.result_text.configure(state='normal')
        self.result_text.delete('1.0', tk.END)
        self.result_text.insert(tk.END, text)
        self.result_text.configure(state='disabled')

    def show_copy_menu(self, event):
        """Μενού Copy για τα αποτελέσματα"""
        menu = tk.Menu(self, tearoff=0)
        menu.add_command(label="Copy", command=lambda: self.result_text.event_generate('<<Copy>>'))
        menu.tk_popup(event.x_root, event.y_root)

    def show_edit_menu(self, event, widget):
        """Μενού Paste για το πεδίο εισαγωγής αναμενόμενης hash"""
        menu = tk.Menu(self, tearoff=0)
        menu.add_command(label="Paste", command=lambda w=widget: w.event_generate('<<Paste>>'))
        menu.tk_popup(event.x_root, event.y_root)

# Εκκίνηση GUI εφαρμογής
if __name__ == '__main__':
    app = IntegrityApp()
    app.mainloop()
