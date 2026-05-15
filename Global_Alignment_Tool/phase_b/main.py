"""
Global Sequence Alignment Tool - Phase B
Command-line interface with database integration
"""

import sys
sys.path.insert(0, r"c:\Users\Ayomiposi Soladoye\Documents\400L OMEGA\CSC442\Global_Alignment_Tool")

from config import SEQUENCE_TYPES, SCORING_PRESETS
from sequence_validator import SequenceValidator
from alignment import NeedlemanWunsch
from database import AlignmentDatabase


class GlobalAlignmentPB:
    """Command-line interface with database for sequence alignment"""
    
    def __init__(self):
        self.db = AlignmentDatabase()
        self.username = None
        self.current_result = None
    
    def display_main_menu(self):
        """Display main menu"""
        print("\n" + "="*70)
        print("GLOBAL SEQUENCE ALIGNMENT TOOL - Phase B")
        print("="*70)
        if self.username:
            print(f"Logged in as: {self.username}")
        print("\n[1] Perform New Alignment")
        print("[2] View My Records")
        print("[3] View All Records")
        print("[4] Change Username")
        print("[5] Exit")
        print("\n" + "="*70)
    
    def set_username(self):
        """Set username"""
        print("\nEnter your username:")
        username = input("Username: ").strip()
        if username:
            self.username = username
            print(f"Welcome, {self.username}!")
        else:
            print("Username cannot be empty.")
    
    def get_sequence_type(self):
        """Get sequence type from user"""
        print("\nSelect sequence type:")
        types = list(SEQUENCE_TYPES.items())
        for i, (key, name) in enumerate(types, 1):
            print(f"  [{i}] {name}")
        
        while True:
            try:
                choice = int(input("\nEnter choice (1-3): "))
                if 1 <= choice <= len(types):
                    return types[choice - 1][0]
                else:
                    print("Invalid choice.")
            except ValueError:
                print("Please enter a valid number.")
    
    def get_scoring_preset(self):
        """Get scoring preset from user"""
        print("\nSelect scoring preset:")
        presets = list(SCORING_PRESETS.items())
        for i, (key, preset) in enumerate(presets, 1):
            print(f"  [{i}] {preset['name']}")
        
        while True:
            try:
                choice = int(input(f"\nEnter choice (1-{len(presets)}): "))
                if 1 <= choice <= len(presets):
                    preset_key = presets[choice - 1][0]
                    return preset_key, SCORING_PRESETS[preset_key]
                else:
                    print("Invalid choice.")
            except ValueError:
                print("Please enter a valid number.")
    
    def get_sequences(self, seq_type):
        """Get two sequences from user"""
        print(f"\nEnter sequences for {seq_type} alignment\n")
        
        while True:
            seq1 = input("Sequence 1: ").strip()
            if seq1:
                valid, msg = SequenceValidator.is_valid_sequence(seq1, seq_type)
                if valid:
                    break
                else:
                    print(f"Invalid: {msg}")
        
        while True:
            seq2 = input("Sequence 2: ").strip()
            if seq2:
                valid, msg = SequenceValidator.is_valid_sequence(seq2, seq_type)
                if valid:
                    break
                else:
                    print(f"Invalid: {msg}")
        
        return seq1, seq2
    
    def display_score_matrix(self, matrix):
        """Display score matrix"""
        print("\nScore Matrix:")
        print("-" * 80)
        for row in matrix[:min(10, len(matrix))]:  # Show first 10 rows
            formatted = " ".join([f"{val:6}" for val in row[:min(10, len(row))]])
            print(formatted)
        if len(matrix) > 10 or len(matrix[0]) > 10:
            print("... (matrix truncated for display)")
    
    def display_alignment_result(self, result, preset_name):
        """Display alignment results"""
        print("\n" + "="*70)
        print("ALIGNMENT RESULTS")
        print("="*70)
        print(f"Sequence Type: {result['seq_type']}")
        print(f"Scoring Preset: {preset_name}")
        print(f"\nScoring Parameters:")
        print(f"  Match: {result['match_score']}")
        print(f"  Mismatch: {result['mismatch_penalty']}")
        print(f"  Gap: {result['gap_penalty']}")
        
        self.display_score_matrix(result['score_matrix'])
        
        print("\n" + "-"*70)
        print("ALIGNED SEQUENCES:")
        print("-"*70)
        print(f"\nSeq1: {result['aligned_seq1']}")
        print(f"      {result['alignment_string']}")
        print(f"Seq2: {result['aligned_seq2']}")
        print(f"\nAlignment Score: {result['score']}")
        print("Legend: | = match, : = mismatch, space = gap")
        print("="*70)
    
    def perform_alignment(self):
        """Perform alignment and save to database"""
        if not self.username:
            print("Please set a username first.")
            return
        
        seq_type = self.get_sequence_type()
        preset_key, preset = self.get_scoring_preset()
        seq1, seq2 = self.get_sequences(seq_type)
        
        print("\nPerforming alignment...")
        nw = NeedlemanWunsch(seq1, seq2, seq_type, preset['match'], preset['mismatch'], preset['gap'])
        result = nw.align()
        
        self.display_alignment_result(result, preset['name'])
        
        # Save to database
        self.db.save_alignment(self.username, result, preset['name'], preset)
        print("\n[OK] Alignment saved to database")
    
    def view_my_records(self):
        """View user's alignment records"""
        if not self.username:
            print("Please set a username first.")
            return
        
        records = self.db.get_user_records(self.username)
        
        if not records:
            print(f"\nNo records for {self.username}")
            return
        
        print(f"\n{'='*70}")
        print(f"My Alignments ({len(records)} total)")
        print(f"{'='*70}\n")
        
        for i, record in enumerate(records[:10], 1):
            print(f"[{i}] {record[-1]}")
            print(f"    Type: {record[2]} | Score: {record[8]} | Preset: {record[9]}")
            print()
    
    def view_all_records(self):
        """View all alignment records"""
        records = self.db.get_all_records()
        
        if not records:
            print("\nNo records in database")
            return
        
        print(f"\n{'='*70}")
        print(f"All Alignments ({len(records)} total)")
        print(f"{'='*70}\n")
        
        for i, record in enumerate(records[:10], 1):
            print(f"[{i}] User: {record[1]} | Type: {record[2]} | Score: {record[8]} | {record[-1]}")
        
        if len(records) > 10:
            print(f"\n... and {len(records) - 10} more records")
    
    def main_loop(self):
        """Main program loop"""
        print("\n" + "="*70)
        print("Welcome to Global Sequence Alignment Tool")
        print("="*70)
        
        self.set_username()
        
        while True:
            self.display_main_menu()
            choice = input("Enter choice: ").strip()
            
            if choice == '1':
                self.perform_alignment()
            elif choice == '2':
                self.view_my_records()
            elif choice == '3':
                self.view_all_records()
            elif choice == '4':
                self.set_username()
            elif choice == '5':
                print("\nThank you for using Global Sequence Alignment Tool!")
                break
            else:
                print("Invalid choice.")


def main():
    """Main entry point"""
    cli = GlobalAlignmentPB()
    cli.main_loop()


if __name__ == "__main__":
    main()
