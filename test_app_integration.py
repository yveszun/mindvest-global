"""
Test app integration with real advocacy data.
Simulates what the Streamlit app does without launching the UI.
"""

from advocacy_finder import (
    find_advocacy_prospects,
    EXAMPLE_BRIEFS,
    VERIFIED_ADVOCACY_PRECEDENTS,
    CURRENT_OPEN_ROUTES
)

print("="*70)
print("APP INTEGRATION TEST")
print("="*70)

# Test 1: Load Indonesian MHA example
print("\n1. LOADING INDONESIAN MHA EXAMPLE")
example = EXAMPLE_BRIEFS['indonesia_imha_deinstitutionalization']
print(f"   Brief: {example['brief'][:80]}...")
print(f"   Country: {example['applicant_country']}")
print(f"   Known funder: {example.get('known_funder')}")

# Test 2: Run matcher
print("\n2. RUNNING MATCHER")
results = find_advocacy_prospects(
    brief=example['brief'],
    applicant_country=example['applicant_country'],
    implementation_countries=example.get('implementation_countries')
)
print(f"   Needs identified: {results['total_needs']}")
print(f"   Total matches: {sum(len(r['matches']) for r in results['needs'])}")

# Test 3: Check if DRAF recovered
print("\n3. CHECKING KNOWN FUNDER RECOVERY")
known_funder = example.get('known_funder')
found_known = False

for need_result in results['needs']:
    for match in need_result['matches']:
        prec = match['precedent']
        if known_funder in prec['funder']:
            found_known = True
            print(f"   ✓ RECOVERED: {prec['funder']}")
            print(f"     Grantee: {prec['grantee']}")
            print(f"     Score: {match['score']:.2f}")
            print(f"     Evidence type: {prec['evidence_type']}")
            print(f"     Route status: {prec['route_status']}")
            print(f"     What established: {prec['what_established'][:100]}...")
            break
    if found_known:
        break

if not found_known:
    print(f"   ✗ FAILED: Known funder {known_funder} not recovered")

# Test 4: Display evidence fields for top match
print("\n4. EVIDENCE DISPLAY CHECK")
top_match = results['needs'][0]['matches'][0] if results['needs'] and results['needs'][0]['matches'] else None
if top_match:
    prec = top_match['precedent']
    print(f"   Named {prec['evidence_type']}: {prec['grantee']} ({prec['year']})")
    print(f"   Amount: {prec['currency']} {prec['amount']:,}" if prec['amount'] else "   Amount: Not disclosed")
    print(f"   What source establishes: {prec['what_established'][:80]}...")
    print(f"   Activities documented: {', '.join(prec['activities_supported'][:2])}")
    print(f"   Application status: {prec['call_status']}")
    print(f"   Applicant fit: {prec['applicant_fit_check'][:80]}...")
    print(f"   Source: {prec['source_url'][:60]}...")

# Test 5: Check current open routes
print("\n5. CURRENT OPEN ROUTES CHECK")
print(f"   Total open routes in database: {len(CURRENT_OPEN_ROUTES)}")
for route in CURRENT_OPEN_ROUTES:
    print(f"   - {route['funder']}: {route['route_status']} ({route.get('deadline_human', 'No deadline')})")

# Test 6: Test FundLife example for open route
print("\n6. FUNDLIFE EXAMPLE (OPEN ROUTE TEST)")
fundlife_example = EXAMPLE_BRIEFS['philippines_fundlife_tfgbv']
fundlife_results = find_advocacy_prospects(
    brief=fundlife_example['brief'],
    applicant_country=fundlife_example['applicant_country']
)

gbv_found = False
for need_result in fundlife_results['needs']:
    for match in need_result['matches']:
        prec = match['precedent']
        if 'GBV Prevention Platform' in prec['funder']:
            gbv_found = True
            print(f"   ✓ RECOVERED: {prec['funder']}")
            print(f"     Route status: {prec['route_status']}")
            print(f"     Call status: {prec['call_status']}")
            break
    if gbv_found:
        break

# Test 7: Independent discovery simulation
print("\n7. INDEPENDENT DISCOVERY SIMULATION")
known_funder = example.get('known_funder')
filtered_precedents = [
    p for p in VERIFIED_ADVOCACY_PRECEDENTS
    if known_funder not in p['funder']
]
print(f"   Filtered precedents: {len(filtered_precedents)} (excluded {len(VERIFIED_ADVOCACY_PRECEDENTS) - len(filtered_precedents)} known records)")

import advocacy_finder
original = advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS
advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS = filtered_precedents

try:
    discovery = find_advocacy_prospects(
        brief=example['brief'],
        applicant_country=example['applicant_country']
    )
    
    unique_funders = set()
    for need_result in discovery['needs']:
        for match in need_result['matches']:
            unique_funders.add(match['precedent']['funder'])
    
    print(f"   Independent leads found: {len(unique_funders)}")
    for funder in list(unique_funders)[:3]:
        print(f"     - {funder}")

finally:
    advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS = original

print("\n" + "="*70)
print("ALL INTEGRATION TESTS COMPLETE")
print("="*70)
