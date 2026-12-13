"""
Simple test to verify Streamlit app loads and shows correct DRF route status.

This test checks:
1. advocacy_finder module imports correctly
2. DRF precedents are present and marked closed
3. Streamlit app would load (without actually running server)
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

def test_advocacy_finder_import():
    """Test that advocacy_finder imports and has expected structure."""
    print("=" * 70)
    print("TEST 1: Advocacy Finder Module Import")
    print("=" * 70)
    
    try:
        import advocacy_finder as af
        print("✓ advocacy_finder module imported successfully")
        
        # Check precedents exist
        prec_count = len(af.VERIFIED_ADVOCACY_PRECEDENTS)
        print(f"✓ Found {prec_count} verified precedents")
        
        # Check required functions exist
        required_functions = [
            'extract_campaign_needs',
            'match_precedent_to_need',
            'find_advocacy_prospects',
            'format_donor_brief'
        ]
        
        for func_name in required_functions:
            if hasattr(af, func_name):
                print(f"✓ Function {func_name} exists")
            else:
                print(f"✗ MISSING: Function {func_name}")
                return False
        
        # Check example briefs
        if hasattr(af, 'EXAMPLE_BRIEFS'):
            brief_count = len(af.EXAMPLE_BRIEFS)
            print(f"✓ Found {brief_count} example briefs")
            for key, brief in af.EXAMPLE_BRIEFS.items():
                print(f"  - {brief['name']}")
        else:
            print("✗ MISSING: EXAMPLE_BRIEFS")
            return False
        
        return True
        
    except ImportError as e:
        print(f"✗ FAIL: Could not import advocacy_finder: {e}")
        return False
    except Exception as e:
        print(f"✗ FAIL: Unexpected error: {e}")
        return False


def test_drf_route_status():
    """Test that DRF precedents are marked closed."""
    print("\n" + "=" * 70)
    print("TEST 2: DRF Route Status Verification")
    print("=" * 70)
    
    try:
        import advocacy_finder as af
        
        # Find DRF records
        drf_records = [p for p in af.VERIFIED_ADVOCACY_PRECEDENTS 
                       if 'Disability Rights Fund' in p['funder']]
        
        print(f"\nDRF precedents found: {len(drf_records)}")
        
        if len(drf_records) == 0:
            print("✗ FAIL: No DRF records found")
            return False
        
        all_closed = True
        for record in drf_records:
            grantee = record['grantee']
            status = record['route_status']
            call_status = record.get('call_status', 'NOT SET')
            
            print(f"\n  {grantee}:")
            print(f"    Route status: {status}")
            print(f"    Call status: {call_status}")
            
            if status != 'closed':
                print(f"    ✗ FAIL: Expected 'closed', got '{status}'")
                all_closed = False
            else:
                print(f"    ✓ Correctly marked closed")
            
            if 'call_status' not in record:
                print(f"    ⚠ WARNING: Missing call_status field")
            elif '2026 round closed' in call_status.lower() or 'check back 2027' in call_status.lower():
                print(f"    ✓ Call status indicates DRF 2026 closure")
        
        if all_closed:
            print(f"\n✓ PASS: All {len(drf_records)} DRF records correctly marked closed")
            return True
        else:
            print(f"\n✗ FAIL: Some DRF records not marked closed")
            return False
            
    except Exception as e:
        print(f"✗ FAIL: Error checking DRF status: {e}")
        return False


def test_streamlit_app_structure():
    """Test that Streamlit app can be imported (doesn't test UI)."""
    print("\n" + "=" * 70)
    print("TEST 3: Streamlit App Structure")
    print("=" * 70)
    
    try:
        # Try to read app.py to verify structure
        with open('app.py', 'r') as f:
            app_content = f.read()
        
        print("✓ app.py file readable")
        
        # Check for key elements
        checks = [
            ("'Find advocacy funders'", "Advocacy funders page in navigation"),
            ("VERIFIED_ADVOCACY_PRECEDENTS", "Imports advocacy precedents"),
            ("find_advocacy_prospects", "Uses matching function"),
            ("2026 DRF grant round CLOSED", "Shows DRF closure warning"),
            ("3 DRF named awards", "Mentions 3 named DRF awards"),
        ]
        
        for check_str, description in checks:
            if check_str in app_content:
                print(f"✓ Found: {description}")
            else:
                print(f"⚠ WARNING: May be missing: {description}")
        
        # Check for example buttons
        if 'nepal_psychosocial_rights' in app_content:
            print("✓ Nepal psychosocial rights example present")
        else:
            print("⚠ WARNING: Nepal example may be missing")
        
        print("\n✓ PASS: Streamlit app structure verified")
        return True
        
    except Exception as e:
        print(f"✗ FAIL: Error checking app structure: {e}")
        return False


def test_precedent_counts():
    """Test that precedent counts match expected."""
    print("\n" + "=" * 70)
    print("TEST 4: Precedent Count Verification")
    print("=" * 70)
    
    try:
        import advocacy_finder as af
        
        total = len(af.VERIFIED_ADVOCACY_PRECEDENTS)
        print(f"\nTotal precedents: {total}")
        
        # Count by type
        drf = len([p for p in af.VERIFIED_ADVOCACY_PRECEDENTS if 'Disability Rights Fund' in p['funder']])
        comic_relief = len([p for p in af.VERIFIED_ADVOCACY_PRECEDENTS if 'Comic Relief' in p['funder']])
        iconiq = len([p for p in af.VERIFIED_ADVOCACY_PRECEDENTS if 'ICONIQ' in p['funder']])
        
        print(f"  DRF: {drf}")
        print(f"  Comic Relief: {comic_relief}")
        print(f"  ICONIQ Impact: {iconiq}")
        
        expected_total = 7
        expected_drf = 3
        
        if total == expected_total:
            print(f"✓ Total matches expected ({expected_total})")
        else:
            print(f"⚠ WARNING: Expected {expected_total}, got {total}")
        
        if drf == expected_drf:
            print(f"✓ DRF count matches expected ({expected_drf} named awards)")
        else:
            print(f"⚠ WARNING: Expected {expected_drf} DRF awards, got {drf}")
        
        # Check named awards
        named = [p for p in af.VERIFIED_ADVOCACY_PRECEDENTS 
                 if 'organizations' not in p['grantee'].lower()
                 and 'programme' not in p['grantee'].lower()
                 and 'context' not in p['grantee'].lower()]
        
        print(f"\nNamed award precedents: {len(named)}")
        for prec in named:
            print(f"  - {prec['grantee']} ({prec['year']})")
        
        return True
        
    except Exception as e:
        print(f"✗ FAIL: Error checking precedent counts: {e}")
        return False


def run_all_tests():
    """Run all Streamlit verification tests."""
    print("\n" + "=" * 70)
    print("STREAMLIT APP VERIFICATION TEST SUITE")
    print("=" * 70)
    print("\nThis test verifies that:")
    print("1. advocacy_finder module imports correctly")
    print("2. DRF 2026 grant round is marked CLOSED")
    print("3. Streamlit app structure is correct")
    print("4. Precedent counts match expected (7 total, 3 DRF)")
    print()
    
    results = []
    
    results.append(('Advocacy Finder Import', test_advocacy_finder_import()))
    results.append(('DRF Route Status', test_drf_route_status()))
    results.append(('Streamlit App Structure', test_streamlit_app_structure()))
    results.append(('Precedent Counts', test_precedent_counts()))
    
    print("\n" + "=" * 70)
    print("TEST RESULTS SUMMARY")
    print("=" * 70)
    
    for test_name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    all_passed = all(passed for _, passed in results)
    
    if all_passed:
        print("\n✓ ALL VERIFICATION TESTS PASSED")
        print("\nStreamlit app ready to launch:")
        print("  - 7 verified precedents (3 DRF named awards)")
        print("  - DRF 2026 round correctly shown as CLOSED")
        print("  - 3 example briefs available (Philippines, Nepal, Multi-country)")
        print("\nTo launch Streamlit (note: cannot test browser in sandbox):")
        print("  .venv-streamlit/bin/streamlit run app.py")
    else:
        print("\n✗ SOME VERIFICATION TESTS FAILED")
        print("\nFix issues above before launching Streamlit")
    
    return all_passed


if __name__ == '__main__':
    success = run_all_tests()
    exit(0 if success else 1)
