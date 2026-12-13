"""
Complete independent discovery analysis for all three retrospective cases.
Shows topic-only vs activity matching on the same filtered records.
"""

from advocacy_finder import (
    find_advocacy_prospects,
    EXAMPLE_BRIEFS,
    VERIFIED_ADVOCACY_PRECEDENTS,
    extract_campaign_needs
)
import advocacy_finder

def analyze_independent_discovery(example_key):
    """Run complete independent discovery analysis for one test case."""
    example = EXAMPLE_BRIEFS[example_key]
    known_funder = example.get('known_funder')
    known_programme = example.get('known_programme')
    
    print("\n" + "="*80)
    print(f"INDEPENDENT DISCOVERY: {example['name']}")
    print("="*80)
    print(f"Known funder to exclude: {known_funder}")
    if known_programme:
        print(f"Known programme to exclude: {known_programme}")
    
    # Filter out known relationships
    filtered_precedents = []
    excluded_count = 0
    excluded_details = []
    
    for p in VERIFIED_ADVOCACY_PRECEDENTS:
        # Exclude if matches known funder
        if known_funder and known_funder in p['funder']:
            excluded_count += 1
            excluded_details.append(f"{p['funder']} - {p['grantee'][:40]} ({p['year']})")
            continue
        
        # Exclude if matches known programme (related grantees from same call)
        if known_programme and known_programme in p['programme']:
            excluded_count += 1
            excluded_details.append(f"{p['funder']} - {p['grantee'][:40]} ({p['year']}) [same programme]")
            continue
        
        # Check for related entities (DRF vs DRAF)
        # DRF and DRAF are related but separate grantmaking entities
        # DRAF = Disability Rights Advocacy Fund (advocacy-specific)
        # DRF = Disability Rights Fund (broader)
        # Count DRF as independent when DRAF is excluded
        
        filtered_precedents.append(p)
    
    print(f"\nFiltered records: {len(filtered_precedents)}")
    print(f"Excluded records: {excluded_count}")
    for detail in excluded_details:
        print(f"  - {detail}")
    
    # Topic-only baseline
    print("\n" + "-"*80)
    print("METHOD 1: TOPIC + GEOGRAPHY BASELINE")
    print("-"*80)
    
    brief_lower = example['brief'].lower()
    
    # Extract topics manually
    topic_keywords = []
    for word in ['mental health', 'disability', 'rights', 'psychosocial', 'youth', 'trans', 'transgender', 
                 'gender', 'violence', 'GBV', 'advocacy', 'coalition', 'legal', 'guardianship']:
        if word in brief_lower:
            topic_keywords.append(word)
    
    print(f"Topics detected in brief: {', '.join(topic_keywords)}")
    
    topic_leads = {}
    for prec in filtered_precedents:
        topic_score = 0
        reasons = []
        
        # Topic matching
        for keyword in topic_keywords:
            for topic in prec.get('topics', []):
                if keyword.lower() in topic.lower():
                    topic_score += 0.1
                    reasons.append(f"topic:{topic}")
                    break
        
        # Geographic match
        applicant_country = example['applicant_country']
        if applicant_country in prec.get('implementation_countries', []):
            topic_score += 0.3
            reasons.append(f"{applicant_country} precedent")
        elif any('Asia' in g or 'Pacific' in g or 'Regional' in g for g in prec.get('geography', [])):
            topic_score += 0.15
            reasons.append("regional Asia-Pacific")
        else:
            topic_score += 0.05
            reasons.append(f"cross-country from {prec.get('grantee_location', 'unknown')}")
        
        if topic_score > 0.15:  # Threshold
            funder_key = f"{prec['funder']} - {prec['programme']}"
            if funder_key not in topic_leads or topic_score > topic_leads[funder_key][2]:
                topic_leads[funder_key] = (prec, '; '.join(reasons[:3]), topic_score)
    
    print(f"\nUnique leads found: {len(topic_leads)}")
    print("\nTop leads by score:")
    for idx, (key, (prec, reason, score)) in enumerate(sorted(topic_leads.items(), key=lambda x: x[1][2], reverse=True), 1):
        print(f"\n{idx}. {prec['funder']}")
        print(f"   Programme: {prec['programme']}")
        print(f"   Award/Route: {prec['grantee'][:60]} ({prec['year']})")
        print(f"   Score: {score:.2f}")
        print(f"   Match: {reason}")
        print(f"   Route: {prec['route_status']}")
        print(f"   Source: {prec['source_url'][:60]}...")
        print(f"   Next action: {prec['next_action_if_match'][:80]}...")
    
    # Activity matching
    print("\n" + "-"*80)
    print("METHOD 2: ACTIVITY MATCHING")
    print("-"*80)
    
    # Temporarily replace precedents
    original = advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS
    advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS = filtered_precedents
    
    try:
        discovery_results = find_advocacy_prospects(
            brief=example['brief'],
            applicant_country=example['applicant_country'],
            implementation_countries=example.get('implementation_countries')
        )
        
        # Extract needs detected
        needs_detected = [n['need']['activity'] for n in discovery_results['needs']]
        print(f"Needs detected: {', '.join(needs_detected)}")
        
        # Collect unique leads
        activity_leads = {}
        for need_result in discovery_results['needs']:
            for match in need_result['matches']:
                prec = match['precedent']
                funder_key = f"{prec['funder']} - {prec['programme']}"
                if funder_key not in activity_leads or match['score'] > activity_leads[funder_key][2]:
                    is_direct = match['classification'] == 'direct_support'
                    activity_leads[funder_key] = (prec, match['explanation'], match['score'], is_direct)
        
        print(f"\nUnique leads found: {len(activity_leads)}")
        print("\nTop leads by score:")
        for idx, (key, (prec, explanation, score, is_direct)) in enumerate(sorted(activity_leads.items(), key=lambda x: x[1][2], reverse=True), 1):
            print(f"\n{idx}. {prec['funder']}")
            print(f"   Programme: {prec['programme']}")
            print(f"   Award/Route: {prec['grantee'][:60]} ({prec['year']})")
            print(f"   Score: {score:.2f}")
            if is_direct:
                print(f"   Classification: ⭐ DIRECT ACTIVITY SUPPORT")
            else:
                print(f"   Classification: Related context")
            print(f"   Match: {explanation}")
            if prec['activities_supported']:
                print(f"   Supported activities: {', '.join(prec['activities_supported'][:2])}")
            print(f"   Route: {prec['route_status']}")
            print(f"   Source: {prec['source_url'][:60]}...")
            print(f"   Next action: {prec['next_action_if_match'][:80]}...")
    
    finally:
        advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS = original
    
    # Comparison analysis
    print("\n" + "-"*80)
    print("COMPARISON ANALYSIS")
    print("-"*80)
    
    # Find what activity matching surfaced that baseline missed
    topic_funders = set(topic_leads.keys())
    activity_funders = set(activity_leads.keys())
    
    activity_only = activity_funders - topic_funders
    topic_only = topic_funders - activity_funders
    both = topic_funders & activity_funders
    
    print(f"\nFound by both methods: {len(both)}")
    for key in list(both)[:3]:
        print(f"  - {key.split(' - ')[0]}")
    
    if activity_only:
        print(f"\n⭐ Found ONLY by activity matching: {len(activity_only)}")
        for key in activity_only:
            prec, explanation, score, is_direct = activity_leads[key]
            print(f"  - {prec['funder']}: {explanation[:60]}")
    else:
        print(f"\n✓ No unique leads from activity matching (both found same funders)")
    
    if topic_only:
        print(f"\nFound ONLY by topic baseline: {len(topic_only)}")
        for key in list(topic_only)[:3]:
            prec, reason, score = topic_leads[key]
            print(f"  - {prec['funder']}: {reason[:60]}")
    
    # Ranking comparison
    topic_top3 = [k for k, _ in sorted(topic_leads.items(), key=lambda x: x[1][2], reverse=True)[:3]]
    activity_top3 = [k for k, _ in sorted(activity_leads.items(), key=lambda x: x[1][2], reverse=True)[:3]]
    
    if topic_top3 != activity_top3:
        print(f"\n📊 Ranking changed:")
        print(f"   Topic baseline top 3:")
        for idx, key in enumerate(topic_top3, 1):
            print(f"      {idx}. {key.split(' - ')[0]}")
        print(f"   Activity matching top 3:")
        for idx, key in enumerate(activity_top3, 1):
            print(f"      {idx}. {key.split(' - ')[0]}")
    else:
        print(f"\n✓ Ranking unchanged (both methods prioritized same top 3)")
    
    # Related entity clarification
    print(f"\n" + "-"*80)
    print("RELATED ENTITY CLARIFICATION")
    print("-"*80)
    
    if 'DRAF' in known_funder:
        # Check if DRF appeared in results
        drf_in_topic = any('Disability Rights Fund' in k and 'Advocacy' not in k for k in topic_leads.keys())
        drf_in_activity = any('Disability Rights Fund' in k and 'Advocacy' not in k for k in activity_leads.keys())
        
        if drf_in_topic or drf_in_activity:
            print("DRF (Disability Rights Fund) vs DRAF (Disability Rights Advocacy Fund):")
            print("  - These are SEPARATE grantmaking entities")
            print("  - DRAF: Advocacy-specific fund (excluded as known funder)")
            print("  - DRF: Broader disability rights fund (counts as independent)")
            print("  - Both housed under same umbrella but make independent funding decisions")
            print("  ✓ DRF counts as independent lead")
    
    if 'GBV Prevention Platform' in known_funder:
        # Check for related GBV grantees
        related_in_results = []
        for key, (prec, _, _, _) in activity_leads.items():
            if 'GBV' in prec['funder'] or 'violence' in prec.get('topics', []):
                related_in_results.append(key)
        
        if related_in_results:
            print("GBV Prevention Platform grantees:")
            print(f"  - Excluded: {excluded_count} records from same funder/programme")
            print("  - Other GBV work: May appear if from different funders")
            print("  ✓ Only same-funder records excluded")
    
    # Final count reconciliation
    print(f"\n" + "-"*80)
    print("COUNT RECONCILIATION")
    print("-"*80)
    print(f"Total precedents in database: {len(VERIFIED_ADVOCACY_PRECEDENTS)}")
    print(f"Excluded (known funder/programme): {excluded_count}")
    print(f"Available for discovery: {len(filtered_precedents)}")
    print(f"Topic baseline found: {len(topic_leads)} unique funders/programmes")
    print(f"Activity matching found: {len(activity_leads)} unique funders/programmes")
    print(f"Found by both: {len(both)}")
    print(f"Activity-only: {len(activity_only)}")
    print(f"Topic-only: {len(topic_only)}")
    
    return {
        'filtered_count': len(filtered_precedents),
        'excluded_count': excluded_count,
        'topic_leads': len(topic_leads),
        'activity_leads': len(activity_leads),
        'both': len(both),
        'activity_only': len(activity_only),
        'ranking_changed': topic_top3 != activity_top3
    }


# Run analysis for all three cases
print("="*80)
print("COMPLETE INDEPENDENT DISCOVERY ANALYSIS")
print("Topic-only vs Activity Matching on Same Filtered Records")
print("="*80)

results = {}
for key in ['indonesia_imha_deinstitutionalization', 'philippines_fundlife_tfgbv', 'regional_aptn_trans_youth']:
    results[key] = analyze_independent_discovery(key)

print("\n" + "="*80)
print("SUMMARY ACROSS ALL THREE CASES")
print("="*80)

for key, result in results.items():
    example = EXAMPLE_BRIEFS[key]
    print(f"\n{example['name']}:")
    print(f"  Filtered records: {result['filtered_count']}")
    print(f"  Topic baseline: {result['topic_leads']} leads")
    print(f"  Activity matching: {result['activity_leads']} leads")
    print(f"  Found by both: {result['both']}")
    print(f"  Activity-only discoveries: {result['activity_only']}")
    print(f"  Ranking changed: {'Yes' if result['ranking_changed'] else 'No'}")

print("\n" + "="*80)
print("ANALYSIS COMPLETE")
print("="*80)
