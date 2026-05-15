"""
Global Sequence Alignment Tool - Main README
"""

# Global Sequence Alignment Tool

## Overview
A comprehensive bioinformatics application implementing the **Needleman-Wunsch algorithm** for global sequence alignment. Built across 5 progressive phases:
- **Phase A**: Core command-line program
- **Phase B**: Database integration 
- **Phase C**: Python Tkinter GUI
- **Phase D**: Web-based Flask application
- **Phase E**: Free hosting deployment

## Features
- ✅ Support for DNA, RNA, and Protein sequences
- ✅ Multiple scoring presets (6 total)
- ✅ Complete score matrix display
- ✅ Visual alignment with match/mismatch/gap indicators
- ✅ Database storage of all alignments
- ✅ User-based record management
- ✅ Web interface with responsive design
- ✅ Comprehensive documentation

## Project Structure

```
Global_Alignment_Tool/
├── config.py                    # Central configuration & scoring presets
├── alignment.py                 # Needleman-Wunsch algorithm
├── sequence_validator.py        # Sequence validation
├── database.py                  # SQLite database management
├── requirements.txt             # Python dependencies
│
├── phase_a/                     # Core CLI Program
│   ├── __init__.py
│   ├── config.py
│   ├── main.py                  # CLI interface
│   └── [runs only]
│
├── phase_b/                     # Database Integration
│   ├── __init__.py
│   ├── config.py
│   └── main.py                  # CLI with database
│
├── phase_c/                     # Python GUI
│   ├── __init__.py
│   ├── config.py
│   └── main_gui.py              # Tkinter interface
│
├── phase_d/                     # Web Application
│   ├── __init__.py
│   ├── config.py
│   ├── app.py                   # Flask server
│   ├── templates/
│   │   └── index.html           # Web UI
│   ├── static/
│   │   ├── style.css            # Responsive styling
│   │   └── script.js            # Client-side logic
│   └── uploads/                 # File uploads
│
├── test_phase_a.py              # Phase A tests (5/5 passing)
├── test_phase_b.py              # Phase B tests
└── README.md                    # This file
```

## Scoring Presets

| Preset | Match | Mismatch | Gap | Use Case |
|--------|-------|----------|-----|----------|
| DNA_STANDARD | 2 | -1 | -2 | General DNA alignment |
| DNA_STRICT | 1 | -3 | -4 | Conservative DNA |
| RNA_STANDARD | 2 | -1 | -2 | General RNA alignment |
| PROTEIN_BLOSUM62 | 4 | -1 | -5 | Protein (BLOSUM62-like) |
| PROTEIN_PAM250 | 2 | -2 | -3 | Protein (PAM250-like) |
| LIBERAL | 1 | -1 | -1 | Permissive alignment |

## Installation

### Requirements
- Python 3.7+
- Flask 3.0.0
- Werkzeug 3.0.0

### Setup
```bash
pip install -r requirements.txt
```

## Usage

### Phase A - CLI
```bash
python phase_a/main.py
```

### Phase B - CLI with Database
```bash
python phase_b/main.py
```

### Phase C - GUI
```bash
python phase_c/main_gui.py
```

### Phase D - Web
```bash
python phase_d/app.py
# Navigate to http://127.0.0.1:5000
```

## Algorithm Details

### Needleman-Wunsch
Global sequence alignment algorithm using dynamic programming:

1. **Initialization**: Fill first row/column with gap penalties
2. **Fill Matrix**: Compare all position pairs with max(match, delete, insert)
3. **Traceback**: Follow optimal path to reconstruct alignment

### Complexity
- **Time**: O(m × n) where m, n = sequence lengths
- **Space**: O(m × n) for matrices

## Database Schema

### alignments table
```sql
CREATE TABLE alignments (
    id INTEGER PRIMARY KEY,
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
```

## API Endpoints (Phase D)

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Web interface |
| `/api/align` | POST | Perform alignment |
| `/api/records/<username>` | GET | Get user records |
| `/api/all-records` | GET | Get all records |
| `/api/stats` | GET | Database statistics |
| `/api/delete-record/<id>` | DELETE | Delete record |

## Alignment Notation
- `|` = Match (identical bases/amino acids)
- `:` = Mismatch (different bases)
- ` ` (space) = Gap (insertion/deletion)

## Testing

### Phase A Tests (5/5 passing)
```bash
python test_phase_a.py
```

- Sequence validation
- Perfect matches
- Mismatches
- Protein alignment
- Scoring presets

### Phase B Tests
```bash
python test_phase_b.py
```

- Database initialization
- Record saving
- Record retrieval
- Statistics

## Notes
- All phases share core modules (alignment.py, config.py, sequence_validator.py, database.py)
- Database automatically initializes on first run
- Web interface responsive (desktop, tablet, mobile)
- Maximum file upload: 16MB

## Future Enhancements
- Smith-Waterman (local alignment)
- Multiple sequence alignment
- Sequence visualization
- Export formats (FASTA, JSON, CSV)
- Advanced scoring matrices (BLOSUM, PAM)

## Author
CSC 442 - Computational Biology  
Global Alignment Tool Assignment
