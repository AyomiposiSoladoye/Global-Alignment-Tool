"""
Configuration for Global Sequence Alignment Tool
Scoring presets and constants
"""

# Sequence type options
SEQUENCE_TYPES = {
    'DNA': 'DNA Sequence',
    'RNA': 'RNA Sequence',
    'PROTEIN': 'Protein Sequence'
}

# Scoring presets - each contains match, mismatch, and gap penalties
SCORING_PRESETS = {
    'DNA_STANDARD': {
        'name': 'DNA Standard',
        'match': 2,
        'mismatch': -1,
        'gap': -2,
        'description': 'Standard DNA scoring: +2 match, -1 mismatch, -2 gap'
    },
    'DNA_STRICT': {
        'name': 'DNA Strict',
        'match': 1,
        'mismatch': -3,
        'gap': -4,
        'description': 'Strict DNA scoring: +1 match, -3 mismatch, -4 gap'
    },
    'PROTEIN_BLOSUM62': {
        'name': 'Protein BLOSUM62',
        'match': 4,
        'mismatch': -1,
        'gap': -5,
        'description': 'BLOSUM62-like scoring: +4 match, -1 mismatch, -5 gap'
    },
    'PROTEIN_PAM250': {
        'name': 'Protein PAM250',
        'match': 2,
        'mismatch': -2,
        'gap': -3,
        'description': 'PAM250-like scoring: +2 match, -2 mismatch, -3 gap'
    },
    'RNA_STANDARD': {
        'name': 'RNA Standard',
        'match': 2,
        'mismatch': -1,
        'gap': -2,
        'description': 'Standard RNA scoring: +2 match, -1 mismatch, -2 gap'
    },
    'LIBERAL': {
        'name': 'Liberal Alignment',
        'match': 1,
        'mismatch': -1,
        'gap': -1,
        'description': 'Liberal scoring: +1 match, -1 mismatch, -1 gap'
    }
}

# Valid bases/characters for each sequence type
VALID_BASES = {
    'DNA': set('ATGCN'),
    'RNA': set('AUGCN'),
    'PROTEIN': set('ACDEFGHIKLMNPQRSTVWYX')
}

# Colors for UI
COLORS = {
    'primary': '#1E90FF',
    'dark': '#0047AB',
    'light': '#E6F2FF',
    'success': '#28A745',
    'error': '#DC3545',
    'warning': '#FFC107',
    'match': '#28A745',
    'mismatch': '#DC3545',
    'gap': '#FFC107',
    'white': '#FFFFFF',
    'text': '#333333'
}

# Database configuration
DATABASE_NAME = "alignments.db"

# Flask configuration
FLASK_DEBUG = True
MAX_CONTENT_LENGTH = 16 * 1024 * 1024
UPLOAD_FOLDER = 'uploads'
