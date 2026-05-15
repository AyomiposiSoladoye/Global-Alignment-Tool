"""
Global Sequence Alignment Tool - Phase C
Python Tkinter GUI
"""

import sys
sys.path.insert(0, r"c:\Users\Ayomiposi Soladoye\Documents\400L OMEGA\CSC442\Global_Alignment_Tool")

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from config import SEQUENCE_TYPES, SCORING_PRESETS, COLORS
from sequence_validator import SequenceValidator
from alignment import NeedlemanWunsch
from database import AlignmentDatabase


class GlobalAlignmentGUI:
    """Tkinter GUI for sequence alignment"""
    
    PRIMARY_BLUE = '#1E90FF'
    DARK_BLUE = '#0047AB'
    LIGHT_BLUE = '#E6F2FF'
    
    def __init__(self, root):
        self.root = root
        self.root.title("Global Sequence Alignment Tool")
        self.root.geometry("1400x900")
        self.root.configure(bg=self.LIGHT_BLUE)
        
        self.db = AlignmentDatabase()
        self.username = None
        self.current_result = None
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create all UI elements"""
        # Header
        header = tk.Frame(self.root, bg=self.DARK_BLUE, height=60)
        header.pack(fill=tk.X)
        
        title = tk.Label(header, text="Global Sequence Alignment Tool - Phase C",
                        fg='white', bg=self.DARK_BLUE, font=('Arial', 16, 'bold'))
        title.pack(pady=10)
        
        # Main content area
        main_frame = tk.Frame(self.root, bg=self.LIGHT_BLUE)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left column - Input
        left_frame = tk.Frame(main_frame, bg='white', relief=tk.SUNKEN, bd=2)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        input_label = tk.Label(left_frame, text="Input Parameters", bg='white',
                              font=('Arial', 12, 'bold'), fg=self.DARK_BLUE)
        input_label.pack(pady=10)
        
        # Username
        tk.Label(left_frame, text="Username:", bg='white').pack(pady=5)
        self.username_var = tk.StringVar()
        username_entry = tk.Entry(left_frame, textvariable=self.username_var, width=30)
        username_entry.pack(pady=5)
        tk.Button(left_frame, text="Set Username", bg=self.PRIMARY_BLUE, fg='white',
                 command=self.set_username).pack(pady=5)
        
        self.username_label = tk.Label(left_frame, text="Not logged in", bg='white', fg='red')
        self.username_label.pack(pady=5)
        
        # Sequence type
        tk.Label(left_frame, text="Sequence Type:", bg='white').pack(pady=5)
        self.seq_type_var = tk.StringVar(value='DNA')
        seq_type_combo = ttk.Combobox(left_frame, textvariable=self.seq_type_var,
                                      values=list(SEQUENCE_TYPES.keys()), state='readonly', width=27)
        seq_type_combo.pack(pady=5)
        
        # Scoring preset
        tk.Label(left_frame, text="Scoring Preset:", bg='white').pack(pady=5)
        self.preset_var = tk.StringVar(value='DNA_STANDARD')
        preset_combo = ttk.Combobox(left_frame, textvariable=self.preset_var,
                                   values=list(SCORING_PRESETS.keys()), state='readonly', width=27)
        preset_combo.pack(pady=5)
        
        # Sequences
        tk.Label(left_frame, text="Sequence 1:", bg='white').pack(pady=5)
        self.seq1_text = scrolledtext.ScrolledText(left_frame, height=5, width=40)
        self.seq1_text.pack(pady=5, padx=5)
        
        tk.Label(left_frame, text="Sequence 2:", bg='white').pack(pady=5)
        self.seq2_text = scrolledtext.ScrolledText(left_frame, height=5, width=40)
        self.seq2_text.pack(pady=5, padx=5)
        
        # Buttons
        button_frame = tk.Frame(left_frame, bg='white')
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="Perform Alignment", bg=self.PRIMARY_BLUE, fg='white',
                 command=self.perform_alignment, width=20).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Clear", bg='#DC3545', fg='white',
                 command=self.clear_inputs, width=10).pack(side=tk.LEFT, padx=5)
        
        # Right column - Results
        right_frame = tk.Frame(main_frame, bg='white', relief=tk.SUNKEN, bd=2)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)
        
        result_label = tk.Label(right_frame, text="Results", bg='white',
                               font=('Arial', 12, 'bold'), fg=self.DARK_BLUE)
        result_label.pack(pady=10)
        
        # Result text area
        self.result_text = scrolledtext.ScrolledText(right_frame, height=30, width=50)
        self.result_text.pack(pady=5, padx=5, fill=tk.BOTH, expand=True)
        
        # Bottom - Buttons
        button_frame2 = tk.Frame(self.root, bg=self.LIGHT_BLUE)
        button_frame2.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Button(button_frame2, text="View My Records", bg=self.PRIMARY_BLUE, fg='white',
                 command=self.view_my_records).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame2, text="View All Records", bg=self.PRIMARY_BLUE, fg='white',
                 command=self.view_all_records).pack(side=tk.LEFT, padx=5)
    
    def set_username(self):
        """Set username"""
        username = self.username_var.get().strip()
        if username:
            self.username = username
            self.username_label.config(text=f"Logged in as: {self.username}", fg=self.PRIMARY_BLUE)
            messagebox.showinfo("Success", f"Welcome, {self.username}!")
        else:
            messagebox.showerror("Error", "Please enter a username")
    
    def perform_alignment(self):
        """Perform alignment"""
        if not self.username:
            messagebox.showerror("Error", "Please set a username first")
            return
        
        seq1 = self.seq1_text.get("1.0", tk.END).strip()
        seq2 = self.seq2_text.get("1.0", tk.END).strip()
        seq_type = self.seq_type_var.get()
        preset_key = self.preset_var.get()
        
        # Validate
        valid1, msg1 = SequenceValidator.is_valid_sequence(seq1, seq_type)
        valid2, msg2 = SequenceValidator.is_valid_sequence(seq2, seq_type)
        
        if not valid1 or not valid2:
            messagebox.showerror("Error", f"Invalid sequences:\n{msg1}\n{msg2}")
            return
        
        # Perform alignment
        preset = SCORING_PRESETS[preset_key]
        nw = NeedlemanWunsch(seq1, seq2, seq_type, preset['match'],
                            preset['mismatch'], preset['gap'])
        result = nw.align()
        
        self.current_result = result
        
        # Save to database
        self.db.save_alignment(self.username, result, preset['name'], preset)
        
        # Display results
        self.display_results(result, preset)
    
    def display_results(self, result, preset):
        """Display alignment results"""
        self.result_text.delete("1.0", tk.END)
        
        output = f"""ALIGNMENT RESULTS
{'='*60}

Sequence Type: {result['seq_type']}
Scoring Preset: {preset['name']}

Scoring Parameters:
  Match: {result['match_score']}
  Mismatch: {result['mismatch_penalty']}
  Gap: {result['gap_penalty']}

Score Matrix (first 10x10):
{'-'*60}
"""
        
        # Add matrix
        matrix = result['score_matrix']
        for i, row in enumerate(matrix[:11]):
            formatted = " ".join([f"{val:6}" for val in row[:11]])
            output += formatted + "\n"
        
        output += f"""
{'-'*60}

ALIGNED SEQUENCES:
{'-'*60}

Seq1: {result['aligned_seq1']}
      {result['alignment_string']}
Seq2: {result['aligned_seq2']}

Alignment Score: {result['score']}

Legend: | = match, : = mismatch, space = gap

{'-'*60}
[OK] Result saved to database
"""
        
        self.result_text.insert("1.0", output)
    
    def clear_inputs(self):
        """Clear input fields"""
        self.seq1_text.delete("1.0", tk.END)
        self.seq2_text.delete("1.0", tk.END)
        self.result_text.delete("1.0", tk.END)
    
    def view_my_records(self):
        """View user's records"""
        if not self.username:
            messagebox.showerror("Error", "Please set a username")
            return
        
        records = self.db.get_user_records(self.username)
        
        if not records:
            messagebox.showinfo("Records", f"No records for {self.username}")
            return
        
        window = tk.Toplevel(self.root)
        window.title("My Records")
        window.geometry("600x400")
        
        text = scrolledtext.ScrolledText(window, height=20, width=70)
        text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        for record in records[:20]:
            text.insert(tk.END, f"[{record[0]}] {record[2]} | Score: {record[8]} | {record[14]}\n")
    
    def view_all_records(self):
        """View all records"""
        records = self.db.get_all_records()
        
        if not records:
            messagebox.showinfo("Records", "No records in database")
            return
        
        window = tk.Toplevel(self.root)
        window.title("All Records")
        window.geometry("600x400")
        
        text = scrolledtext.ScrolledText(window, height=20, width=70)
        text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        for record in records[:20]:
            text.insert(tk.END, f"[{record[0]}] User: {record[1]} | {record[2]} | Score: {record[8]} | {record[14]}\n")


def main():
    """Main entry point"""
    root = tk.Tk()
    gui = GlobalAlignmentGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
