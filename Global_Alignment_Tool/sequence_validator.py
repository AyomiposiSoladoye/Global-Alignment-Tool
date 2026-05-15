"""
Sequence Validator - Validates and processes sequences
"""

from config import VALID_BASES, SEQUENCE_TYPES


class SequenceValidator:
    """Validates DNA, RNA, and Protein sequences"""
    
    @staticmethod
    def clean_sequence(sequence):
        """Remove whitespace and convert to uppercase"""
        return ''.join(sequence.split()).upper()
    
    @staticmethod
    def is_valid_sequence(sequence, seq_type):
        """
        Validate sequence against allowed bases for type
        
        Args:
            sequence (str): Sequence to validate
            seq_type (str): 'DNA', 'RNA', or 'PROTEIN'
            
        Returns:
            tuple: (is_valid, message)
        """
        if not sequence or not sequence.strip():
            return False, "Sequence is empty"
        
        if seq_type not in VALID_BASES:
            return False, f"Unknown sequence type: {seq_type}"
        
        cleaned = SequenceValidator.clean_sequence(sequence)
        valid_bases = VALID_BASES[seq_type]
        
        invalid_chars = set(cleaned) - valid_bases
        
        if invalid_chars:
            return False, f"Invalid characters for {seq_type}: {', '.join(sorted(invalid_chars))}"
        
        return True, "Valid sequence"
    
    @staticmethod
    def get_alignment_matrix_display(matrix):
        """
        Format alignment matrix for display
        
        Args:
            matrix (list): 2D matrix
            
        Returns:
            str: Formatted matrix string
        """
        if not matrix:
            return ""
        
        lines = []
        for row in matrix:
            # Format each row with proper spacing
            formatted_row = [f"{val:6}" for val in row]
            lines.append("".join(formatted_row))
        
        return "\n".join(lines)
    
    @staticmethod
    def format_alignment_display(seq1, seq2, alignment_string, score):
        """
        Format aligned sequences for display
        
        Args:
            seq1 (str): First aligned sequence
            seq2 (str): Second aligned sequence
            alignment_string (str): Match/mismatch/gap string
            score (int): Final alignment score
            
        Returns:
            str: Formatted alignment display
        """
        lines = []
        lines.append(f"Seq1: {seq1}")
        lines.append(f"      {alignment_string}")
        lines.append(f"Seq2: {seq2}")
        lines.append(f"\nAlignment Score: {score}")
        
        return "\n".join(lines)
