"""
Regression test: Route status integrity checks.

Ensures that:
1. A past geographic expansion cannot turn a closed round into an open route
2. A historical award with an active funder cannot be marked 'open' if current call is closed
3. Route status accurately reflects current call status, not historical activity
"""

import advocacy_finder as af


def test_drf_2026_closed():
    """Test that DRF 2026 grant round is marked CLOSED across all records."""
    drf_records = [p for p in af.VERIFIED_ADVOCACY_PRECEDENTS 
                   if 'Disability Rights Fund' in p['funder']]
    
    print("=" * 70)
    print("REGRESSION TEST: DRF 2026 Grant Round Status")
    print("=" * 70)
    
    if not drf_records:
        print("✗ FAIL: No DRF records found")
        return False
    
    all_closed = True
    for record in drf_records:
        grantee = record['grantee']
        status = record['route_status']
        call_status = record.get('call_status', 'NOT SET')
        
        print(f"\nDRF Award: {grantee}")
        print(f"  Route status: {status}")
        print(f"  Call status: {call_status}")
        print(f"  Year: {record['year']}")
        print(f"  Historical precedent: {record.get('historical_precedent', False)}")
        
        if status == 'open':
            print(f"  ✗ FAIL: DRF award marked 'open' but 2026 round is CLOSED")
            all_closed = False
        else:
            print(f"  ✓ PASS: Correctly marked '{status}'")
    
    # Verify call_status field exists and indicates closure
    missing_call_status = [r for r in drf_records if 'call_status' not in r]
    if missing_call_status:
        print(f"\n✗ WARNING: {len(missing_call_status)} DRF records missing 'call_status' field")
        for r in missing_call_status:
            print(f"  - {r['grantee']}")
    
    if all_closed and not missing_call_status:
        print(f"\n✓ PASS: All {len(drf_records)} DRF records correctly marked as closed")
        return True
    else:
        print(f"\n✗ FAIL: DRF route status check failed")
        return False


def test_historical_expansion_vs_current_call():
    """Test that geographic expansion in 2025 doesn't override 2026 closure."""
    print("\n" + "=" * 70)
    print("REGRESSION TEST: Historical Expansion vs Current Call Status")
    print("=" * 70)
    
    drf_records = [p for p in af.VERIFIED_ADVOCACY_PRECEDENTS 
                   if 'Disability Rights Fund' in p['funder']]
    
    # Check for any notes mentioning geographic expansion
    expansion_mentions = []
    for record in drf_records:
        notes = record.get('notes', '')
        if '2025' in notes or 'expansion' in notes.lower() or 'opened to' in notes.lower():
            expansion_mentions.append(record)
    
    print(f"\nRecords mentioning geographic expansion: {len(expansion_mentions)}")
    
    all_pass = True
    for record in expansion_mentions:
        grantee = record['grantee']
        status = record['route_status']
        
        print(f"\n{grantee}:")
        print(f"  Mentions expansion/opening in notes")
        print(f"  Route status: {status}")
        
        if status == 'open':
            print(f"  ✗ FAIL: Geographic expansion mentioned but current call is CLOSED")
            all_pass = False
        else:
            print(f"  ✓ PASS: Correctly marked '{status}' despite expansion mentions")
    
    if all_pass:
        print(f"\n✓ PASS: Geographic expansion does not override closed call status")
        return True
    else:
        print(f"\n✗ FAIL: Historical expansion incorrectly treated as open route")
        return False


def test_route_status_field_coverage():
    """Test that all records have required route status fields."""
    print("\n" + "=" * 70)
    print("REGRESSION TEST: Route Status Field Coverage")
    print("=" * 70)
    
    required_fields = ['route_status', 'route_last_checked']
    recommended_fields = ['call_status', 'historical_precedent', 'next_action_if_match']
    
    all_pass = True
    
    print(f"\nTotal precedents: {len(af.VERIFIED_ADVOCACY_PRECEDENTS)}")
    
    # Check required fields
    for field in required_fields:
        missing = [p for p in af.VERIFIED_ADVOCACY_PRECEDENTS if field not in p]
        if missing:
            print(f"\n✗ FAIL: {len(missing)} records missing required field '{field}'")
            for p in missing:
                print(f"  - {p['grantee']}")
            all_pass = False
        else:
            print(f"\n✓ PASS: All records have '{field}' field")
    
    # Check recommended fields for closed routes
    closed_routes = [p for p in af.VERIFIED_ADVOCACY_PRECEDENTS if p['route_status'] == 'closed']
    
    print(f"\nClosed routes: {len(closed_routes)}")
    
    for field in recommended_fields:
        missing = [p for p in closed_routes if field not in p]
        if missing:
            print(f"  ⚠ WARNING: {len(missing)} closed routes missing recommended '{field}' field")
        else:
            print(f"  ✓ All closed routes have '{field}' field")
    
    return all_pass


def test_no_open_routes_without_verification():
    """Test that no routes are marked 'open' without recent verification."""
    print("\n" + "=" * 70)
    print("REGRESSION TEST: Open Routes Must Have Recent Verification")
    print("=" * 70)
    
    from datetime import datetime, timedelta
    
    open_routes = [p for p in af.VERIFIED_ADVOCACY_PRECEDENTS if p['route_status'] == 'open']
    
    print(f"\nOpen routes found: {len(open_routes)}")
    
    if len(open_routes) == 0:
        print("✓ PASS: No open routes (expected given DRF 2026 closure)")
        return True
    
    all_pass = True
    cutoff_date = datetime(2026, 12, 1)  # Routes should be verified in Dec 2026
    
    for record in open_routes:
        grantee = record['grantee']
        last_checked = record['route_last_checked']
        
        print(f"\n{grantee}:")
        print(f"  Route status: open")
        print(f"  Last checked: {last_checked}")
        
        # Parse date
        try:
            check_date = datetime.strptime(last_checked, '%Y-%m-%d')
            if check_date < cutoff_date:
                print(f"  ✗ FAIL: Open route not verified recently (before {cutoff_date.date()})")
                all_pass = False
            else:
                print(f"  ✓ Recent verification")
        except:
            print(f"  ✗ FAIL: Cannot parse date '{last_checked}'")
            all_pass = False
    
    if all_pass:
        print(f"\n✓ PASS: All open routes recently verified")
    else:
        print(f"\n✗ FAIL: Some open routes not recently verified")
    
    return all_pass


def run_all_tests():
    """Run all regression tests."""
    print("\n" + "=" * 70)
    print("ROUTE STATUS REGRESSION TEST SUITE")
    print("=" * 70)
    print("\nVerifying that:")
    print("1. DRF 2026 grant round is marked CLOSED")
    print("2. Historical geographic expansion doesn't override current closure")
    print("3. All records have required route status fields")
    print("4. No routes marked 'open' without recent verification")
    print()
    
    results = []
    
    results.append(('DRF 2026 Closed', test_drf_2026_closed()))
    results.append(('Historical Expansion vs Current Call', test_historical_expansion_vs_current_call()))
    results.append(('Route Status Field Coverage', test_route_status_field_coverage()))
    results.append(('Open Routes Verification', test_no_open_routes_without_verification()))
    
    print("\n" + "=" * 70)
    print("REGRESSION TEST RESULTS")
    print("=" * 70)
    
    for test_name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    all_passed = all(passed for _, passed in results)
    
    if all_passed:
        print("\n✓ ALL REGRESSION TESTS PASSED")
        print("\nRoute status integrity verified:")
        print("  - DRF 2026 round correctly marked closed")
        print("  - Historical activity doesn't create false open routes")
        print("  - All required fields present")
    else:
        print("\n✗ SOME REGRESSION TESTS FAILED")
        print("\nFix issues above before continuing")
    
    return all_passed


if __name__ == '__main__':
    success = run_all_tests()
    exit(0 if success else 1)
