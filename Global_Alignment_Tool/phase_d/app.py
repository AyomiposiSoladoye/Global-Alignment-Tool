"""
Global Sequence Alignment Tool - Phase D
Flask web application
"""

import sys
sys.path.insert(0, r"c:\Users\Ayomiposi Soladoye\Documents\400L OMEGA\CSC442\Global_Alignment_Tool")

from flask import Flask, render_template, request, jsonify
from config import SEQUENCE_TYPES, SCORING_PRESETS
from sequence_validator import SequenceValidator
from alignment import NeedlemanWunsch
from database import AlignmentDatabase


app = Flask(__name__)
app.config['DEBUG'] = True
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.config['UPLOAD_FOLDER'] = 'uploads'

db = AlignmentDatabase()


@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html', 
                         seq_types=SEQUENCE_TYPES, 
                         presets=SCORING_PRESETS)


@app.route('/api/align', methods=['POST'])
def align():
    """Perform sequence alignment"""
    try:
        data = request.json
        
        username = data.get('username', '').strip()
        seq1 = data.get('seq1', '').strip()
        seq2 = data.get('seq2', '').strip()
        seq_type = data.get('seq_type', 'DNA')
        preset_key = data.get('preset', 'DNA_STANDARD')
        
        # Validate inputs
        if not username:
            return jsonify({'success': False, 'error': 'Username required'}), 400
        
        valid1, msg1 = SequenceValidator.is_valid_sequence(seq1, seq_type)
        valid2, msg2 = SequenceValidator.is_valid_sequence(seq2, seq_type)
        
        if not valid1 or not valid2:
            return jsonify({'success': False, 'error': f'Invalid sequences: {msg1} {msg2}'}), 400
        
        if preset_key not in SCORING_PRESETS:
            return jsonify({'success': False, 'error': 'Invalid preset'}), 400
        
        preset = SCORING_PRESETS[preset_key]
        
        # Perform alignment
        nw = NeedlemanWunsch(seq1, seq2, seq_type, preset['match'],
                            preset['mismatch'], preset['gap'])
        result = nw.align()
        
        # Save to database
        db.save_alignment(username, result, preset['name'], preset)
        
        return jsonify({
            'success': True,
            'aligned_seq1': result['aligned_seq1'],
            'aligned_seq2': result['aligned_seq2'],
            'alignment_string': result['alignment_string'],
            'score': result['score'],
            'matrix': result['score_matrix'],
            'seq_type': result['seq_type'],
            'preset_name': preset['name'],
            'match_score': result['match_score'],
            'mismatch_penalty': result['mismatch_penalty'],
            'gap_penalty': result['gap_penalty']
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/records/<username>', methods=['GET'])
def get_user_records(username):
    """Get user's records"""
    try:
        records = db.get_user_records(username)
        
        formatted_records = []
        for record in records[:50]:
            formatted_records.append({
                'id': record[0],
                'username': record[1],
                'seq_type': record[2],
                'score': record[8],
                'preset': record[9],
                'timestamp': record[14]
            })
        
        return jsonify({'success': True, 'records': formatted_records})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/all-records', methods=['GET'])
def get_all_records():
    """Get all records"""
    try:
        records = db.get_all_records()
        
        formatted_records = []
        for record in records[:100]:
            formatted_records.append({
                'id': record[0],
                'username': record[1],
                'seq_type': record[2],
                'score': record[8],
                'preset': record[9],
                'timestamp': record[14]
            })
        
        total_records = db.get_record_count()
        total_users = db.get_user_count()
        
        return jsonify({
            'success': True,
            'records': formatted_records,
            'total_records': total_records,
            'total_users': total_users
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get database statistics"""
    try:
        total_records = db.get_record_count()
        total_users = db.get_user_count()
        
        return jsonify({
            'success': True,
            'total_records': total_records,
            'total_users': total_users
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/delete-record/<int:record_id>', methods=['DELETE'])
def delete_record(record_id):
    """Delete a record"""
    try:
        db.delete_record(record_id)
        return jsonify({'success': True})
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
