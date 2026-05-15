"""
Validation tests for Phase A - Core Alignment Program
"""

import sys
sys.path.insert(0, r"c:\Users\Ayomiposi Soladoye\Documents\400L OMEGA\CSC442\Global_Alignment_Tool")

from config import SEQUENCE_TYPES, SCORING_PRESETS
from sequence_validator import SequenceValidator
from alignment import NeedlemanWunsch


def test_sequence_validation():
    """Test sequence validation"""
    print("\nTest 1: Sequence Validation")
    print("-" * 70)
    
    # Test DNA
    valid, msg = SequenceValidator.is_valid_sequence("ATGC", "DNA")
    if valid:
        print("[PASS] Valid DNA sequence accepted")
    else:
        print(f"[FAIL] Valid DNA rejected: {msg}")
        return False
    
    # Test invalid DNA
    valid, msg = SequenceValidator.is_valid_sequence("ATGCX", "DNA")
    if not valid:
        print("[PASS] Invalid DNA sequence rejected")
    else:
        print("[FAIL] Invalid DNA accepted")
        return False
    
    # Test RNA
    valid, msg = SequenceValidator.is_valid_sequence("AUGC", "RNA")
    if valid:
        print("[PASS] Valid RNA sequence accepted")
    else:
        print("[FAIL] Valid RNA rejected")
        return False
    
    return True


def test_needleman_wunsch():
    """Test Needleman-Wunsch algorithm"""
    print("\nTest 2: Needleman-Wunsch Algorithm")
    print("-" * 70)
    
    try:
        seq1 = "ATGC"
        seq2 = "ATGC"
        
        nw = NeedlemanWunsch(
            seq1, seq2, "DNA",
            match_score=2,
            mismatch_penalty=-1,
            gap_penalty=-2
        )
        
        result = nw.align()
        
        if result['score'] == 8:  # 4 perfect matches * 2
            print(f"[PASS] Perfect match score: {result['score']}")
        else:
            print(f"[FAIL] Expected score 8, got {result['score']}")
            return False
        
        if result['alignment_string'] == '||||':
            print("[PASS] Alignment string correct")
        else:
            print(f"[FAIL] Alignment string incorrect: {result['alignment_string']}")
            return False
        
        return True
    
    except Exception as e:
        print(f"[FAIL] Algorithm error: {str(e)}")
        return False


def test_mismatches():
    """Test alignment with mismatches"""
    print("\nTest 3: Alignment with Mismatches")
    print("-" * 70)
    
    try:
        seq1 = "ATGC"
        seq2 = "ATCC"
        
        nw = NeedlemanWunsch(
            seq1, seq2, "DNA",
            match_score=2,
            mismatch_penalty=-1,
            gap_penalty=-2
        )
        
        result = nw.align()
        
        if '|' in result['alignment_string'] and ':' in result['alignment_string']:
            print(f"[PASS] Mismatch detected in alignment: {result['alignment_string']}")
            print(f"       Score: {result['score']}")
        else:
            print(f"[FAIL] Mismatch not properly detected")
            return False
        
        return True
    
    except Exception as e:
        print(f"[FAIL] Mismatch test error: {str(e)}")
        return False


def test_protein_alignment():
    """Test protein alignment"""
    print("\nTest 4: Protein Alignment")
    print("-" * 70)
    
    try:
        seq1 = "MVLSPADKTNV"
        seq2 = "MVSPADKTNV"
        
        nw = NeedlemanWunsch(
            seq1, seq2, "PROTEIN",
            match_score=4,
            mismatch_penalty=-1,
            gap_penalty=-5
        )
        
        result = nw.align()
        
        if result['score'] > 0:
            print(f"[PASS] Protein alignment successful")
            print(f"       Score: {result['score']}")
            print(f"       Alignment: {result['alignment_string']}")
        else:
            print(f"[FAIL] Unexpected score: {result['score']}")
            return False
        
        return True
    
    except Exception as e:
        print(f"[FAIL] Protein alignment error: {str(e)}")
        return False


def test_scoring_presets():
    """Test that scoring presets are properly defined"""
    print("\nTest 5: Scoring Presets")
    print("-" * 70)
    
    required_presets = ['DNA_STANDARD', 'DNA_STRICT', 'PROTEIN_BLOSUM62', 'RNA_STANDARD']
    
    for preset_name in required_presets:
        if preset_name in SCORING_PRESETS:
            preset = SCORING_PRESETS[preset_name]
            if all(k in preset for k in ['match', 'mismatch', 'gap']):
                print(f"[PASS] {preset_name}: {preset['name']}")
            else:
                print(f"[FAIL] {preset_name}: Missing parameters")
                return False
        else:
            print(f"[FAIL] Missing preset: {preset_name}")
            return False
    
    return True


def main():
    """Run all tests"""
    print("\n" + "="*70)
    print("PHASE A - GLOBAL ALIGNMENT TOOL TEST SUITE")
    print("="*70)
    
    tests = [
        test_sequence_validation,
        test_needleman_wunsch,
        test_mismatches,
        test_protein_alignment,
        test_scoring_presets
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"\n[ERROR] {test.__name__}: {str(e)}")
            failed += 1
    
    print("\n" + "="*70)
    print(f"RESULTS: {passed} passed, {failed} failed out of {len(tests)} tests")
    
    if failed == 0:
        print("\nALL TESTS PASSED! Phase A is ready.")
    else:
        print(f"\n{failed} TESTS FAILED")
    
    print("="*70 + "\n")
    
    return failed == 0


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
