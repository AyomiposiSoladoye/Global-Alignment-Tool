"""
Needleman-Wunsch Algorithm Implementation
Global sequence alignment
"""

from sequence_validator import SequenceValidator
from config import VALID_BASES


class NeedlemanWunsch:
    """Implements the Needleman-Wunsch algorithm for global sequence alignment"""
    
    def __init__(self, seq1, seq2, seq_type, match_score, mismatch_penalty, gap_penalty):
        """
        Initialize alignment
        
        Args:
            seq1 (str): First sequence
            seq2 (str): Second sequence
            seq_type (str): 'DNA', 'RNA', or 'PROTEIN'
            match_score (int): Score for matching bases
            mismatch_penalty (int): Penalty for mismatches
            gap_penalty (int): Penalty for gaps
        """
        self.seq1 = SequenceValidator.clean_sequence(seq1)
        self.seq2 = SequenceValidator.clean_sequence(seq2)
        self.seq_type = seq_type
        self.match_score = match_score
        self.mismatch_penalty = mismatch_penalty
        self.gap_penalty = gap_penalty
        
        self.m = len(self.seq1)
        self.n = len(self.seq2)
        
        # Initialize matrices
        self.score_matrix = [[0] * (self.n + 1) for _ in range(self.m + 1)]
        self.traceback_matrix = [['' for _ in range(self.n + 1)] for _ in range(self.m + 1)]
        
        self.aligned_seq1 = ""
        self.aligned_seq2 = ""
        self.alignment_string = ""
        self.final_score = 0
        
        # For debugging/display
        self.calculation_steps = []
    
    def score_function(self, base1, base2):
        """
        Calculate score for two bases
        
        Args:
            base1 (str): First base
            base2 (str): Second base
            
        Returns:
            int: Score (match or mismatch)
        """
        if base1 == base2:
            return self.match_score
        else:
            return self.mismatch_penalty
    
    def initialize_matrix(self):
        """Initialize first row and column with gap penalties"""
        # First row
        for j in range(self.n + 1):
            self.score_matrix[0][j] = j * self.gap_penalty
            if j > 0:
                self.traceback_matrix[0][j] = 'L'  # Left (gap in seq1)
        
        # First column
        for i in range(self.m + 1):
            self.score_matrix[i][0] = i * self.gap_penalty
            if i > 0:
                self.traceback_matrix[i][0] = 'U'  # Up (gap in seq2)
    
    def fill_matrix(self):
        """Fill the score matrix using dynamic programming"""
        for i in range(1, self.m + 1):
            for j in range(1, self.n + 1):
                # Calculate three possible scores
                match_score = self.score_matrix[i-1][j-1] + self.score_function(self.seq1[i-1], self.seq2[j-1])
                delete_score = self.score_matrix[i-1][j] + self.gap_penalty  # Gap in seq2
                insert_score = self.score_matrix[i][j-1] + self.gap_penalty  # Gap in seq1
                
                # Choose maximum
                self.score_matrix[i][j] = max(match_score, delete_score, insert_score)
                
                # Record direction for traceback
                if self.score_matrix[i][j] == match_score:
                    self.traceback_matrix[i][j] = 'D'  # Diagonal (match/mismatch)
                elif self.score_matrix[i][j] == delete_score:
                    self.traceback_matrix[i][j] = 'U'  # Up (gap in seq2)
                else:
                    self.traceback_matrix[i][j] = 'L'  # Left (gap in seq1)
        
        self.final_score = self.score_matrix[self.m][self.n]
    
    def traceback(self):
        """Traceback to find the optimal alignment"""
        aligned1 = []
        aligned2 = []
        align_str = []
        
        i, j = self.m, self.n
        
        while i > 0 or j > 0:
            if i == 0:
                # Gap in seq1
                aligned1.append('-')
                aligned2.append(self.seq2[j-1])
                align_str.append(' ')
                j -= 1
            elif j == 0:
                # Gap in seq2
                aligned1.append(self.seq1[i-1])
                aligned2.append('-')
                align_str.append(' ')
                i -= 1
            else:
                direction = self.traceback_matrix[i][j]
                
                if direction == 'D':
                    # Diagonal - match or mismatch
                    base1 = self.seq1[i-1]
                    base2 = self.seq2[j-1]
                    aligned1.append(base1)
                    aligned2.append(base2)
                    
                    if base1 == base2:
                        align_str.append('|')  # Match
                    else:
                        align_str.append(':')  # Mismatch
                    
                    i -= 1
                    j -= 1
                elif direction == 'U':
                    # Up - gap in seq2
                    aligned1.append(self.seq1[i-1])
                    aligned2.append('-')
                    align_str.append(' ')
                    i -= 1
                else:  # 'L'
                    # Left - gap in seq1
                    aligned1.append('-')
                    aligned2.append(self.seq2[j-1])
                    align_str.append(' ')
                    j -= 1
        
        self.aligned_seq1 = ''.join(reversed(aligned1))
        self.aligned_seq2 = ''.join(reversed(aligned2))
        self.alignment_string = ''.join(reversed(align_str))
    
    def align(self):
        """Perform the alignment"""
        self.initialize_matrix()
        self.fill_matrix()
        self.traceback()
        
        return {
            'seq1': self.seq1,
            'seq2': self.seq2,
            'aligned_seq1': self.aligned_seq1,
            'aligned_seq2': self.aligned_seq2,
            'alignment_string': self.alignment_string,
            'score': self.final_score,
            'score_matrix': self.score_matrix,
            'seq_type': self.seq_type,
            'match_score': self.match_score,
            'mismatch_penalty': self.mismatch_penalty,
            'gap_penalty': self.gap_penalty
        }
    
    def get_scoring_summary(self):
        """Get summary of scoring parameters"""
        return f"""
        Scoring Parameters:
        - Match Score: {self.match_score}
        - Mismatch Penalty: {self.mismatch_penalty}
        - Gap Penalty: {self.gap_penalty}
        - Sequence Type: {self.seq_type}
        
        Result:
        - Alignment Score: {self.final_score}
        - Seq1 Length: {len(self.seq1)} -> {len(self.aligned_seq1)} (aligned)
        - Seq2 Length: {len(self.seq2)} -> {len(self.aligned_seq2)} (aligned)
        """
