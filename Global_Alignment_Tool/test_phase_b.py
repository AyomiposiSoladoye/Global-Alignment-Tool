"""
Validation tests for Phase B - Database Integration
"""

import sys
sys.path.insert(0, r"c:\Users\Ayomiposi Soladoye\Documents\400L OMEGA\CSC442\Global_Alignment_Tool")

from database import AlignmentDatabase
from alignment import NeedlemanWunsch
from config import SCORING_PRESETS
import os


def test_database_init():
    """Test database initialization"""
    print("\nTest 1: Database Initialization")
    print("-" * 70)
    
    try:
        db = AlignmentDatabase('test_align.db')
        if os.path.exists('test_align.db'):
            print("[PASS] Database created")
            return True
        else:
            print("[FAIL] Database not created")
            return False
    except Exception as e:
        print(f"[FAIL] Error: {str(e)}")
        return False


def test_save_alignment():
    """Test saving alignment to database"""
    print("\nTest 2: Save Alignment")
    print("-" * 70)
    
    try:
        db = AlignmentDatabase('test_align.db')
        
        nw = NeedlemanWunsch("ATGC", "ATGC", "DNA", 2, -1, -2)
        result = nw.align()
        
        db.save_alignment("testuser", result, "DNA_STANDARD", SCORING_PRESETS['DNA_STANDARD'])
        
        print("[PASS] Alignment saved successfully")
        return True
    except Exception as e:
        print(f"[FAIL] Error: {str(e)}")
        return False


def test_get_records():
    """Test retrieving records"""
    print("\nTest 3: Get Records")
    print("-" * 70)
    
    try:
        db = AlignmentDatabase('test_align.db')
        records = db.get_user_records("testuser")
        
        if len(records) > 0:
            print(f"[PASS] Retrieved {len(records)} record(s)")
            return True
        else:
            print("[FAIL] No records found")
            return False
    except Exception as e:
        print(f"[FAIL] Error: {str(e)}")
        return False


def test_statistics():
    """Test database statistics"""
    print("\nTest 4: Database Statistics")
    print("-" * 70)
    
    try:
        db = AlignmentDatabase('test_align.db')
        
        total = db.get_record_count()
        users = db.get_user_count()
        
        if total > 0 and users > 0:
            print(f"[PASS] Total records: {total}, Total users: {users}")
            return True
        else:
            print("[FAIL] Statistics invalid")
            return False
    except Exception as e:
        print(f"[FAIL] Error: {str(e)}")
        return False


def main():
    """Run all tests"""
    print("\n" + "="*70)
    print("PHASE B - DATABASE INTEGRATION TEST SUITE")
    print("="*70)
    
    tests = [
        test_database_init,
        test_save_alignment,
        test_get_records,
        test_statistics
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
    
    # Cleanup
    if os.path.exists('test_align.db'):
        os.remove('test_align.db')
    
    print("\n" + "="*70)
    print(f"RESULTS: {passed} passed, {failed} failed out of {len(tests)} tests")
    
    if failed == 0:
        print("\nALL TESTS PASSED! Phase B is ready.")
    else:
        print(f"\n{failed} TESTS FAILED")
    
    print("="*70 + "\n")
    
    return failed == 0


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
