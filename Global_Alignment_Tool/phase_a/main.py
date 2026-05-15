"""
Global Sequence Alignment Tool - Phase A
Command-line interface for Needleman-Wunsch algorithm
"""

import sys
sys.path.insert(0, r"c:\Users\Ayomiposi Soladoye\Documents\400L OMEGA\CSC442\Global_Alignment_Tool")

from config import SEQUENCE_TYPES, SCORING_PRESETS
from sequence_validator import SequenceValidator
from alignment import NeedlemanWunsch


class GlobalAlignmentCLI:
    """Command-line interface for sequence alignment"""
    
    def __init__(self):
        self.current_result = None
    
    def display_menu(self):
        """Display main menu"""
        print("\n" + "="*70)
        print("GLOBAL SEQUENCE ALIGNMENT TOOL")
        print("="*70)
        print("\n[1] Perform New Alignment")
        print("[2] Exit")
        print("\n" + "="*70)
    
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
                    print("Invalid choice. Please try again.")
            except ValueError:
                print("Please enter a valid number.")
    
    def get_scoring_preset(self):
        """Get scoring preset from user"""
        print("\nSelect scoring preset:")
        presets = list(SCORING_PRESETS.items())
        for i, (key, preset) in enumerate(presets, 1):
            print(f"  [{i}] {preset['name']}")
            print(f"      {preset['description']}")
        
        while True:
            try:
                choice = int(input(f"\nEnter choice (1-{len(presets)}): "))
                if 1 <= choice <= len(presets):
                    preset_key = presets[choice - 1][0]
                    return SCORING_PRESETS[preset_key]
                else:
                    print("Invalid choice. Please try again.")
            except ValueError:
                print("Please enter a valid number.")
    
    def get_sequences(self, seq_type):
        """Get two sequences from user"""
        print(f"\nEnter sequences for {seq_type} alignment")
        print("(Enter sequences on a single line, whitespace will be ignored)\n")
        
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
        """Display the score matrix"""
        print("\nScore Matrix:")
        print("-" * 80)
        
        # Format and display
        for i, row in enumerate(matrix):
            formatted_row = " ".join([f"{val:7}" for val in row])
            print(formatted_row)
    
    def perform_alignment(self):
        """Perform a sequence alignment"""
        print("\n" + "="*70)
        print("NEW SEQUENCE ALIGNMENT")
        print("="*70)
        
        # Get inputs
        seq_type = self.get_sequence_type()
        preset = self.get_scoring_preset()
        seq1, seq2 = self.get_sequences(seq_type)
        
        # Perform alignment
        print("\nPerforming alignment...")
        nw = NeedlemanWunsch(
            seq1, seq2, seq_type,
            preset['match'],
            preset['mismatch'],
            preset['gap']
        )
        
        result = nw.align()
        self.current_result = result
        
        # Display results
        print("\n" + "="*70)
        print("ALIGNMENT RESULTS")
        print("="*70)
        
        # Display parameters
        print(f"\nSequence Type: {seq_type}")
        print(f"Scoring Preset: {preset['name']}")
        print(nw.get_scoring_summary())
        
        # Display score matrix
        self.display_score_matrix(result['score_matrix'])
        
        # Display alignment
        print("\n" + "-"*70)
        print("ALIGNED SEQUENCES:")
        print("-"*70)
        print(f"\nSeq1: {result['aligned_seq1']}")
        print(f"      {result['alignment_string']}")
        print(f"Seq2: {result['aligned_seq2']}")
        print(f"\nAlignment Score: {result['score']}")
        print("\n" + "-"*70)
        print("Legend: | = match, : = mismatch, space = gap")
        print("="*70)
    
    def main_loop(self):
        """Main program loop"""
        while True:
            self.display_menu()
            choice = input("Enter choice: ").strip()
            
            if choice == '1':
                self.perform_alignment()
            elif choice == '2':
                print("\nThank you for using Global Sequence Alignment Tool!")
                break
            else:
                print("Invalid choice. Please try again.")


def main():
    """Main entry point"""
    cli = GlobalAlignmentCLI()
    cli.main_loop()


if __name__ == "__main__":
    main()
