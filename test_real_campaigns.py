"""
Benchmark tests for real retrospective campaign cases.

Tests whether MindVest's advocacy finder can:
1. RECOVER known funders from actual funded projects
2. DISCOVER independent leads when known funder excluded
3. MEASURE what activity matching adds vs topic baseline

Test cases use actual funded projects:
- Indonesian Mental Health Association (DRAF $61K 2022)
- FundLife Philippines (GBV Platform 2025)
- APTN/Youth LEAD Transcending Borders (Robert Carr 2024)
"""

import pytest
from advocacy_finder import (
    find_advocacy_prospects,
    VERIFIED_ADVOCACY_PRECEDENTS,
    EXAMPLE_BRIEFS
)


def test_indonesia_imha_recovers_known_funder():
    """
    Test case: Indonesian Mental Health Association guardianship campaign
    Known funder: DRAF $61,000 (2022)
    Expected: Matcher should recover DRAF record
    """
    case = EXAMPLE_BRIEFS['indonesia_imha_deinstitutionalization']
    
    # Run matcher
    results = find_advocacy_prospects(
        brief=case['brief'],
        applicant_country=case['applicant_country'],
        implementation_countries=case['implementation_countries']
    )
    
    # Check if DRAF recovered
    all_matches = []
    for need_result in results['needs']:
        for match in need_result['matches']:
            all_matches.append(match['precedent'])
    
    draf_matches = [
        p for p in all_matches 
        if 'Disability Rights Advocacy Fund' in p['funder']
        and p['grantee'] == 'Yayasan Indonesian Mental Health Association (Indonesia)'
    ]
    
    assert len(draf_matches) > 0, "FAILED: Matcher did not recover known DRAF funder for Indonesian MHA"
    
    # Report recovery
    print("\n" + "="*70)
    print("RECOVERY TEST: Indonesian MHA Deinstitutionalization")
    print("="*70)
    print(f"Known funder: {case['known_funder']} (${case['known_amount']:,}, {case['known_year']})")
    print(f"✓ RECOVERED: Found DRAF record in matches")
    print(f"  Record: {draf_matches[0]['what_established']}")
    print(f"  Activities: {', '.join(draf_matches[0]['activities_supported'])}")
    print("="*70)


def test_indonesia_imha_discovers_independent_leads():
    """
    Test: Exclude DRAF, run discovery for independent leads
    Measures: What else does matcher find for similar advocacy?
    """
    case = EXAMPLE_BRIEFS['indonesia_imha_deinstitutionalization']
    
    # Temporarily filter out DRAF
    import advocacy_finder
    original_precedents = advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS
    
    filtered_precedents = [
        p for p in original_precedents
        if 'Disability Rights Advocacy Fund' not in p['funder']
    ]
    
    advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS = filtered_precedents
    
    try:
        results = find_advocacy_prospects(
            brief=case['brief'],
            applicant_country=case['applicant_country'],
            implementation_countries=case['implementation_countries']
        )
        
        # Collect all matches
        independent_leads = []
        for need_result in results['needs']:
            for match in need_result['matches']:
                independent_leads.append({
                    'funder': match['precedent']['funder'],
                    'programme': match['precedent']['programme'],
                    'score': match['score'],
                    'explanation': match['explanation'],
                    'route_status': match['precedent']['route_status']
                })
        
        # Report
        print("\n" + "="*70)
        print("DISCOVERY TEST: Indonesian MHA (DRAF excluded)")
        print("="*70)
        print(f"Known funder excluded: {case['known_funder']}")
        print(f"Independent leads found: {len(independent_leads)}")
        
        if independent_leads:
            print("\nTop 3 independent leads:")
            for i, lead in enumerate(independent_leads[:3], 1):
                print(f"\n{i}. {lead['funder']} - {lead['programme']}")
                print(f"   Score: {lead['score']:.2f}")
                print(f"   Match: {lead['explanation']}")
                print(f"   Status: {lead['route_status']}")
        else:
            print("\n⚠ No independent leads found - database needs expansion")
        
        print("="*70)
        
    finally:
        # Restore original
        advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS = original_precedents


def test_philippines_fundlife_recovers_known_funder():
    """
    Test case: FundLife Girls Got This Circle TFGBV prevention
    Known funder: Southeast Asia GBV Prevention Platform (2025)
    Expected: Matcher should recover GBV Platform record
    """
    case = EXAMPLE_BRIEFS['philippines_fundlife_tfgbv']
    
    results = find_advocacy_prospects(
        brief=case['brief'],
        applicant_country=case['applicant_country'],
        implementation_countries=case['implementation_countries']
    )
    
    # Check if GBV Platform recovered
    all_matches = []
    for need_result in results['needs']:
        for match in need_result['matches']:
            all_matches.append(match['precedent'])
    
    gbv_matches = [
        p for p in all_matches
        if 'Southeast Asia GBV Prevention Platform' in p['funder']
        and 'FundLife' in p['grantee']
    ]
    
    assert len(gbv_matches) > 0, "FAILED: Matcher did not recover known GBV Platform funder for FundLife"
    
    print("\n" + "="*70)
    print("RECOVERY TEST: FundLife TFGBV Coalition")
    print("="*70)
    print(f"Known funder: {case['known_funder']} ({case['known_year']})")
    print(f"✓ RECOVERED: Found GBV Platform record in matches")
    print(f"  Record: {gbv_matches[0]['what_established']}")
    print(f"  Project: {gbv_matches[0]['grantee']}")
    print("="*70)


def test_philippines_fundlife_discovers_independent_leads():
    """
    Test: Exclude GBV Platform, discover independent leads
    """
    case = EXAMPLE_BRIEFS['philippines_fundlife_tfgbv']
    
    import advocacy_finder
    original_precedents = advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS
    
    filtered_precedents = [
        p for p in original_precedents
        if 'Southeast Asia GBV Prevention Platform' not in p['funder']
    ]
    
    advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS = filtered_precedents
    
    try:
        results = find_advocacy_prospects(
            brief=case['brief'],
            applicant_country=case['applicant_country'],
            implementation_countries=case['implementation_countries']
        )
        
        independent_leads = []
        for need_result in results['needs']:
            for match in need_result['matches']:
                independent_leads.append({
                    'funder': match['precedent']['funder'],
                    'programme': match['precedent']['programme'],
                    'score': match['score'],
                    'explanation': match['explanation'],
                    'route_status': match['precedent']['route_status']
                })
        
        print("\n" + "="*70)
        print("DISCOVERY TEST: FundLife TFGBV (GBV Platform excluded)")
        print("="*70)
        print(f"Known funder excluded: {case['known_funder']}")
        print(f"Independent leads found: {len(independent_leads)}")
        
        if independent_leads:
            print("\nTop 3 independent leads:")
            for i, lead in enumerate(independent_leads[:3], 1):
                print(f"\n{i}. {lead['funder']} - {lead['programme']}")
                print(f"   Score: {lead['score']:.2f}")
                print(f"   Match: {lead['explanation']}")
                print(f"   Status: {lead['route_status']}")
        else:
            print("\n⚠ No independent leads found")
        
        print("="*70)
        
    finally:
        advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS = original_precedents


def test_regional_aptn_recovers_known_funder():
    """
    Test case: APTN/Youth LEAD Transcending Borders trans youth
    Known funder: Robert Carr Fund (2024)
    Expected: Matcher should recover Robert Carr record
    """
    case = EXAMPLE_BRIEFS['regional_aptn_trans_youth']
    
    results = find_advocacy_prospects(
        brief=case['brief'],
        applicant_country=case['applicant_country'],
        implementation_countries=case['implementation_countries']
    )
    
    all_matches = []
    for need_result in results['needs']:
        for match in need_result['matches']:
            all_matches.append(match['precedent'])
    
    robert_carr_matches = [
        p for p in all_matches
        if 'Robert Carr Fund' in p['funder']
    ]
    
    assert len(robert_carr_matches) > 0, "FAILED: Matcher did not recover known Robert Carr funder for APTN/Youth LEAD"
    
    print("\n" + "="*70)
    print("RECOVERY TEST: APTN/Youth LEAD Trans Youth")
    print("="*70)
    print(f"Known funder: {case['known_funder']} ({case['known_year']})")
    print(f"✓ RECOVERED: Found Robert Carr record in matches")
    print(f"  Record: {robert_carr_matches[0]['what_established']}")
    print("="*70)


def test_regional_aptn_discovers_independent_leads():
    """
    Test: Exclude Robert Carr, discover independent leads
    """
    case = EXAMPLE_BRIEFS['regional_aptn_trans_youth']
    
    import advocacy_finder
    original_precedents = advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS
    
    filtered_precedents = [
        p for p in original_precedents
        if 'Robert Carr Fund' not in p['funder']
    ]
    
    advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS = filtered_precedents
    
    try:
        results = find_advocacy_prospects(
            brief=case['brief'],
            applicant_country=case['applicant_country'],
            implementation_countries=case['implementation_countries']
        )
        
        independent_leads = []
        for need_result in results['needs']:
            for match in need_result['matches']:
                independent_leads.append({
                    'funder': match['precedent']['funder'],
                    'programme': match['precedent']['programme'],
                    'score': match['score'],
                    'explanation': match['explanation'],
                    'route_status': match['precedent']['route_status']
                })
        
        print("\n" + "="*70)
        print("DISCOVERY TEST: APTN Trans Youth (Robert Carr excluded)")
        print("="*70)
        print(f"Known funder excluded: {case['known_funder']}")
        print(f"Independent leads found: {len(independent_leads)}")
        
        if independent_leads:
            print("\nTop 3 independent leads:")
            for i, lead in enumerate(independent_leads[:3], 1):
                print(f"\n{i}. {lead['funder']} - {lead['programme']}")
                print(f"   Score: {lead['score']:.2f}")
                print(f"   Match: {lead['explanation']}")
                print(f"   Status: {lead['route_status']}")
        else:
            print("\n⚠ No independent leads found")
        
        print("="*70)
        
    finally:
        advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS = original_precedents


def test_activity_matching_vs_topic_baseline():
    """
    Benchmark: Compare topic+geography baseline vs activity matching
    
    Uses Indonesia MHA case to show what activity matching adds:
    - Baseline: topic overlap (mental health, disability rights) + Indonesia geography
    - Activity layer: matches advocacy activities (guardianship reform, deinstitutionalization)
    """
    case = EXAMPLE_BRIEFS['indonesia_imha_deinstitutionalization']
    
    results = find_advocacy_prospects(
        brief=case['brief'],
        applicant_country=case['applicant_country'],
        implementation_countries=case['implementation_countries']
    )
    
    # Collect matches and categorize
    activity_matches = []
    topic_only_matches = []
    
    for need_result in results['needs']:
        for match in need_result['matches']:
            if match['classification'] == 'direct_support':
                activity_matches.append({
                    'funder': match['precedent']['funder'],
                    'score': match['score'],
                    'explanation': match['explanation']
                })
            elif match['classification'] == 'related_context':
                topic_only_matches.append({
                    'funder': match['precedent']['funder'],
                    'score': match['score'],
                    'explanation': match['explanation']
                })
    
    print("\n" + "="*70)
    print("BASELINE COMPARISON: Activity Matching vs Topic Overlap")
    print("="*70)
    print(f"Test case: {case['name']}")
    print(f"\nDIRECT ACTIVITY MATCHES: {len(activity_matches)}")
    for match in activity_matches[:3]:
        print(f"  • {match['funder']} (score: {match['score']:.2f})")
        print(f"    {match['explanation']}")
    
    print(f"\nTOPIC-ONLY MATCHES: {len(topic_only_matches)}")
    for match in topic_only_matches[:3]:
        print(f"  • {match['funder']} (score: {match['score']:.2f})")
        print(f"    {match['explanation']}")
    
    print("\n" + "="*70)
    print("INTERPRETATION:")
    print("- Direct activity matches = supports same advocacy activities")
    print("- Topic-only matches = related theme but different activities")
    print("- Activity matching narrows from broad topics to specific precedents")
    print("="*70)


def test_database_coverage_summary():
    """
    Report: What's in the database and what's missing
    """
    precedents = VERIFIED_ADVOCACY_PRECEDENTS
    
    # Count by evidence type
    awards = [p for p in precedents if p['evidence_type'] == 'award']
    listings = [p for p in precedents if p['evidence_type'] == 'grantee_listing']
    programmes = [p for p in precedents if p['evidence_type'] in ['programme', 'programme_context']]
    
    # Count by geography
    countries = set()
    for p in precedents:
        countries.update(p.get('implementation_countries', []))
    
    # Count by funder
    funders = set(p['funder'] for p in precedents)
    
    # Route status
    closed_routes = [p for p in precedents if p['route_status'] == 'closed']
    
    print("\n" + "="*70)
    print("DATABASE COVERAGE SUMMARY")
    print("="*70)
    print(f"Total precedents: {len(precedents)}")
    print(f"\nEvidence types:")
    print(f"  - Full awards (amount/activities): {len(awards)}")
    print(f"  - Grantee listings (confirmed funding): {len(listings)}")
    print(f"  - Programme context: {len(programmes)}")
    print(f"\nGeographic coverage: {len(countries)} countries/regions")
    print(f"  {', '.join(sorted(list(countries)[:10]))}")
    print(f"\nFunders: {len(funders)}")
    for funder in sorted(funders):
        funder_count = len([p for p in precedents if p['funder'] == funder])
        print(f"  - {funder}: {funder_count} records")
    print(f"\nRoute status:")
    print(f"  - All historical: {len(closed_routes)}/{len(precedents)}")
    print(f"\nCurrent open routes: See CURRENT_OPEN_ROUTES structure")
    print("="*70)


if __name__ == '__main__':
    # Run all tests with output
    print("\n" + "="*70)
    print("RETROSPECTIVE CAMPAIGN BENCHMARK TESTS")
    print("Testing whether MindVest recovers known funders from real projects")
    print("="*70)
    
    # Recovery tests
    test_indonesia_imha_recovers_known_funder()
    test_philippines_fundlife_recovers_known_funder()
    test_regional_aptn_recovers_known_funder()
    
    # Discovery tests
    test_indonesia_imha_discovers_independent_leads()
    test_philippines_fundlife_discovers_independent_leads()
    test_regional_aptn_discovers_independent_leads()
    
    # Benchmarks
    test_activity_matching_vs_topic_baseline()
    test_database_coverage_summary()
    
    print("\n" + "="*70)
    print("TESTS COMPLETE")
    print("="*70)
