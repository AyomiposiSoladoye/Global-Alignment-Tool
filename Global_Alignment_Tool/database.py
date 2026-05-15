"""
Database module for storing alignment records
"""

import sqlite3
from datetime import datetime
from config import DATABASE_NAME


class AlignmentDatabase:
    """Manages database of alignments"""
    
    def __init__(self, db_name=DATABASE_NAME):
        self.db_name = db_name
        self.init_database()
    
    def init_database(self):
        """Create database table if not exists"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS alignments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                seq_type TEXT NOT NULL,
                seq1 TEXT NOT NULL,
                seq2 TEXT NOT NULL,
                aligned_seq1 TEXT NOT NULL,
                aligned_seq2 TEXT NOT NULL,
                alignment_string TEXT NOT NULL,
                alignment_score INTEGER NOT NULL,
                scoring_preset TEXT NOT NULL,
                match_score INTEGER NOT NULL,
                mismatch_penalty INTEGER NOT NULL,
                gap_penalty INTEGER NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_alignment(self, username, alignment_result, preset_name, scoring):
        """Save alignment result to database"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO alignments 
            (username, seq_type, seq1, seq2, aligned_seq1, aligned_seq2, 
             alignment_string, alignment_score, scoring_preset, 
             match_score, mismatch_penalty, gap_penalty)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            username,
            alignment_result['seq_type'],
            alignment_result['seq1'],
            alignment_result['seq2'],
            alignment_result['aligned_seq1'],
            alignment_result['aligned_seq2'],
            alignment_result['alignment_string'],
            alignment_result['score'],
            preset_name,
            scoring['match'],
            scoring['mismatch'],
            scoring['gap']
        ))
        
        conn.commit()
        conn.close()
        
        return True
    
    def get_all_records(self):
        """Get all records"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM alignments ORDER BY timestamp DESC')
        records = cursor.fetchall()
        conn.close()
        
        return records
    
    def get_user_records(self, username):
        """Get records for a specific user"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM alignments WHERE username = ? ORDER BY timestamp DESC', (username,))
        records = cursor.fetchall()
        conn.close()
        
        return records
    
    def delete_record(self, record_id):
        """Delete a record"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM alignments WHERE id = ?', (record_id,))
        conn.commit()
        conn.close()
        
        return True
    
    def get_record_count(self):
        """Get total number of records"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM alignments')
        count = cursor.fetchone()[0]
        conn.close()
        
        return count
    
    def get_user_count(self):
        """Get number of unique users"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(DISTINCT username) FROM alignments')
        count = cursor.fetchone()[0]
        conn.close()
        
        return count
    
    def clear_all_records(self):
        """Clear all records (use with caution)"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM alignments')
        conn.commit()
        conn.close()
        
        return True
