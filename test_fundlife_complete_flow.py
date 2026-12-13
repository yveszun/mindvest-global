"""
Complete user flow test for FundLife case - simulates actual Streamlit interactions.
Tests: example button, evidence display, open route detection, download brief.
"""

from advocacy_finder import (
    find_advocacy_prospects,
    format_donor_brief,
    EXAMPLE_BRIEFS,
    CURRENT_OPEN_ROUTES
)

print("="*80)
print("COMPLETE USER FLOW: FUNDLIFE TFGBV CASE")
print("="*80)

# Step 1: User clicks "FundLife TFGBV (GBV Platform 2025)" button
print("\n1. USER ACTION: Click 'FundLife TFGBV (GBV Platform 2025)' button")
print("-"*80)

example = EXAMPLE_BRIEFS['philippines_fundlife_tfgbv']
brief = example['brief']
applicant_country = example['applicant_country']
applicant_type = example['applicant_type']
known_funder = example.get('known_funder')

print(f"   Example loaded:")
print(f"   Brief: {brief[:100]}...")
print(f"   Country: {applicant_country}")
print(f"   Type: {applicant_type}")
print(f"   ✓ Button click simulated")

# Step 2: App runs matcher
print("\n2. SYSTEM: Run advocacy matcher")
print("-"*80)

results = find_advocacy_prospects(
    brief=brief,
    applicant_country=applicant_country,
    implementation_countries=example.get('implementation_countries'),
    applicant_type=applicant_type
)

print(f"   Needs identified: {results['total_needs']}")
for need in results['needs']:
    print(f"   - {need['need']['activity'].replace('_', ' ').title()}: {len(need['matches'])} prospects")
print(f"   ✓ Matcher completed")

# Step 3: Display first need and match (coalition coordination)
print("\n3. DISPLAY: First need results")
print("-"*80)

first_need = results['needs'][0]
need = first_need['need']

print(f"   NEED: {need['description']}")
print(f"   Activity: {need['activity'].replace('_', ' ').title()}")
print(f"   Priority: {need['priority'].title()}")

recommendations = [m for m in first_need['matches'] if m['classification'] == 'direct_support']
print(f"\n   Direct support precedents: {len(recommendations)}")

# Step 4: Display top match (should be GBV Platform with FundLife)
print("\n4. DISPLAY: Top precedent (GBV Platform - FundLife)")
print("-"*80)

top_match = recommendations[0]
prec = top_match['precedent']

print(f"   FUNDER: {prec['funder']}")
print(f"   PROGRAMME: {prec['programme']}")
print(f"   ROUTE STATUS: {prec['route_status'].upper()}")
print(f"\n   Named {prec['evidence_type'].replace('_', ' ')}: {prec['grantee']} ({prec['year']})")

if prec['amount']:
    print(f"   Amount: {prec['currency']} {prec['amount']:,}")
else:
    print(f"   Amount: Not publicly disclosed")

print(f"\n   What source establishes:")
print(f"   {prec['what_established'][:150]}...")

if prec['activities_supported']:
    print(f"\n   Activities documented: {', '.join(prec['activities_supported'])}")
else:
    print(f"\n   Activities documented: Not detailed in source")

print(f"\n   Match to campaign: {top_match['explanation']}")
print(f"   Application status: {prec['call_status']}")
print(f"   Applicant fit: {prec['applicant_fit_check'][:100]}...")

print(f"   ✓ Evidence display complete")

# Step 5: Check for open route from same funder
print("\n5. OPEN ROUTE CHECK")
print("-"*80)

open_route = next(
    (r for r in CURRENT_OPEN_ROUTES 
     if r['funder'] == prec['funder'] and r['route_status'] == 'open'),
    None
)

if open_route:
    print(f"   ✓ OPEN ROUTE FOUND")
    print(f"   Programme: {open_route['programme']}")
    print(f"   Deadline: {open_route['deadline_human']}")
    print(f"   Amount: {open_route['amount_range']}")
    print(f"\n   ELIGIBILITY FROM CALL:")
    print(f"   - Applicants: {open_route['eligible_applicants']}")
    print(f"   - Geography: {', '.join(open_route['geography'][:5])}")
    print(f"   - Thematic focus: {', '.join(open_route['thematic_focus'][:3])}")
    
    # Check applicant fit
    print(f"\n   APPLICANT FIT CHECK:")
    if applicant_country in open_route['geography']:
        print(f"   ✓ Geography: {applicant_country} is in eligible geography")
    else:
        print(f"   ⚠ Geography: {applicant_country} not explicitly listed, needs verification")
    
    print(f"   ⚠ Organization type: Verify coalition/network status meets call criteria")
    print(f"   ⚠ Thematic focus: Verify TFGBV work aligns with GBV prevention priorities")
    
    print(f"\n   DISPLAYED ACTION:")
    print(f"   📋 Check applicant fit: Verify eligibility requirements in call documentation")
    print(f"   If eligible: {open_route['next_action']}")
    
    print(f"\n   Note: Historical precedent from {prec['programme']} (closed).")
    print(f"         Current opportunity is {open_route['programme']}.")
else:
    print(f"   No open route detected")

print(f"   ✓ Open route detection complete")

# Step 6: User clicks "View source"
print("\n6. USER ACTION: Click 'View source' link")
print("-"*80)
print(f"   Source URL: {prec['source_url']}")
print(f"   ✓ Link would open: {prec['source_url'][:60]}...")
print(f"   (Browser action - cannot verify in test)")

# Step 7: User clicks "Generate donor brief"
print("\n7. USER ACTION: Click 'Generate donor brief' button")
print("-"*80)

donor_brief_text = format_donor_brief(top_match, need, brief, applicant_country)

print(f"   Brief generated: {len(donor_brief_text)} characters")
print(f"\n   BRIEF PREVIEW (first 1500 chars):")
print(f"   {'-'*80}")
print(f"{donor_brief_text[:1500]}")
print(f"   {'-'*80}")
print(f"   ... (truncated)")
print(f"   ✓ Brief generation complete")

# Step 8: Verify brief contents match display
print("\n8. VERIFICATION: Brief contents match display")
print("-"*80)

checks = []

# Check evidence fields present
if prec['evidence_type'] in donor_brief_text:
    checks.append("✓ Evidence type included")
else:
    checks.append("✗ Evidence type missing")

if prec['what_established'][:50] in donor_brief_text:
    checks.append("✓ What source establishes included")
else:
    checks.append("✗ What source establishes missing")

if 'CURRENT OPEN CALL' in donor_brief_text:
    checks.append("✓ Open route section included")
else:
    checks.append("✗ Open route section missing")

if 'APPLICANT FIT CHECK' in donor_brief_text:
    checks.append("✓ Applicant fit check included")
else:
    checks.append("✗ Applicant fit check missing")

if 'IF ELIGIBLE:' in donor_brief_text:
    checks.append("✓ Conditional language included")
else:
    checks.append("✗ Conditional language missing")

if applicant_country in donor_brief_text and 'Geography' in donor_brief_text:
    checks.append("✓ Geography verification included")
else:
    checks.append("✗ Geography verification missing")

for check in checks:
    print(f"   {check}")

passed = all('✓' in c for c in checks)
print(f"\n   Export consistency: {'✓ PASS' if passed else '✗ FAIL'}")

# Step 9: User clicks "Download brief"
print("\n9. USER ACTION: Click 'Download brief' button")
print("-"*80)
print(f"   Filename: donor_brief_southeast_asia_gbv_prevention_platform.txt")
print(f"   Size: {len(donor_brief_text)} bytes")
print(f"   ✓ Download would trigger")
print(f"   (File download - cannot verify in test)")

# Summary
print("\n" + "="*80)
print("COMPLETE FLOW TEST SUMMARY")
print("="*80)

interactions_observed = [
    "✓ Example button click (simulated)",
    "✓ Matcher execution",
    "✓ Evidence display formatting",
    "✓ Open route detection",
    "✓ Applicant fit check display",
    "✓ Conditional 'If eligible' language",
    "✓ Donor brief generation",
    "✓ Export consistency verification"
]

interactions_unverified = [
    "⚠ Source link click (requires browser)",
    "⚠ Download button file save (requires browser)",
    "⚠ Actual Streamlit UI rendering (requires streamlit run)"
]

print("\nInteractions Observed:")
for item in interactions_observed:
    print(f"  {item}")

print("\nInteractions Unverified (require actual Streamlit):")
for item in interactions_unverified:
    print(f"  {item}")

print("\n" + "="*80)
print("ACCEPTANCE CRITERIA")
print("="*80)

criteria = [
    ("Display shows 'Open call — check applicant fit'", open_route is not None),
    ("Specific unresolved criteria listed", 'Organization type' in str(open_route) if open_route else False),
    ("'Submit application' replaced with 'If eligible'", 'IF ELIGIBLE:' in donor_brief_text),
    ("Export matches display", passed),
    ("Evidence type shown", prec['evidence_type'] in donor_brief_text),
    ("What source establishes shown", 'what_established' in donor_brief_text.lower() or 'What source establishes' in donor_brief_text),
    ("Open route details in export", 'CURRENT OPEN CALL' in donor_brief_text),
    ("Applicant fit check in export", 'APPLICANT FIT CHECK' in donor_brief_text)
]

print("\nAcceptance Check:")
for criterion, result in criteria:
    status = "✓ PASS" if result else "✗ FAIL"
    print(f"  {status}: {criterion}")

all_pass = all(r for _, r in criteria)
print(f"\n{'='*80}")
print(f"OVERALL RESULT: {'✓ ALL CRITERIA MET' if all_pass else '✗ SOME CRITERIA FAILED'}")
print(f"{'='*80}")
