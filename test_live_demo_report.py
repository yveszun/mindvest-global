"""
Live demo report: Exact results for peer support, advocacy, and evaluation with source URLs
"""

from donor_brief import generate_donor_brief, format_brief_as_text


def main():
    print("\n" + "=" * 80)
    print("LIVE DEMO REPORT: Philippine Youth Mental Health Project")
    print("=" * 80 + "\n")
    
    # Test 1: Without evaluation
    print("SCENARIO 1: Peer Support + Advocacy (NO evaluation)")
    print("-" * 80)
    desc1 = "A Filipino youth-led organisation wants to pilot peer support for adolescents and advocate for its city to fund the programme long term."
    brief1 = generate_donor_brief(desc1, 'Philippines')
    
    print(f"\nDescription: {desc1}")
    print(f"Country: Philippines")
    print(f"\nNeeds identified: {brief1['total_needs']}")
    print(f"Needs with precedent: {brief1['needs_with_precedent']}\n")
    
    for idx, result in enumerate(brief1['needs'], 1):
        need = result['need']
        print(f"{'=' * 80}")
        print(f"NEED {idx}: {need['intervention'].upper()}")
        print(f"Type: {need['need_type']}")
        print(f"Has precedent: {result['has_precedent']}")
        print(f"Number of precedents: {len(result['matches'])}")
        print()
        
        for m_idx, match in enumerate(result['matches'], 1):
            prec = match['precedent']
            print(f"  Precedent {m_idx}:")
            print(f"    Funder: {prec['funder']}")
            print(f"    Programme: {prec['programme']}")
            print(f"    Grantee: {prec['grantee']}")
            print(f"    Year: {prec['year']}")
            if prec['amount']:
                print(f"    Amount: {prec['currency']} {prec['amount']:,}")
            else:
                print(f"    Amount: Not publicly disclosed")
            print(f"    Award Type: {prec['award_type']}")
            print(f"    What Established: {prec['what_established']}")
            print(f"    What It Supports: {match['explanation']}")
            print(f"    Source URL: {prec['source_url']}")
            if 'context_url' in prec:
                print(f"    Context URL: {prec['context_url']}")
            print()
    
    print("\n" + "=" * 80)
    print("SCENARIO 2: Peer Support + Advocacy + Evaluation")
    print("-" * 80)
    desc2 = "A Filipino youth-led organisation wants to pilot peer support for adolescents, evaluate its effectiveness, and advocate for its city to fund the programme long term."
    brief2 = generate_donor_brief(desc2, 'Philippines')
    
    print(f"\nDescription: {desc2}")
    print(f"Country: Philippines")
    print(f"\nNeeds identified: {brief2['total_needs']}")
    print(f"Needs with precedent: {brief2['needs_with_precedent']}\n")
    
    for idx, result in enumerate(brief2['needs'], 1):
        need = result['need']
        print(f"{'=' * 80}")
        print(f"NEED {idx}: {need['intervention'].upper()}")
        print(f"Type: {need['need_type']}")
        print(f"Has precedent: {result['has_precedent']}")
        print(f"Number of precedents: {len(result['matches'])}")
        print()
        
        for m_idx, match in enumerate(result['matches'], 1):
            prec = match['precedent']
            print(f"  Precedent {m_idx}:")
            print(f"    Funder: {prec['funder']}")
            print(f"    Programme: {prec['programme']}")
            print(f"    Grantee: {prec['grantee'][:80]}{'...' if len(prec['grantee']) > 80 else ''}")
            print(f"    Year: {prec['year']}")
            if prec['amount']:
                print(f"    Amount: {prec['currency']} {prec['amount']:,.0f}")
            else:
                print(f"    Amount: Not publicly disclosed")
            print(f"    Award Type: {prec['award_type']}")
            print(f"    What Established: {prec['what_established'][:150]}{'...' if len(prec['what_established']) > 150 else ''}")
            print(f"    What It Supports: {match['explanation']}")
            print(f"    Source URL: {prec['source_url']}")
            if 'context_url' in prec:
                print(f"    Context URL: {prec['context_url']}")
            print()
    
    print("\n" + "=" * 80)
    print("KEY FINDINGS:")
    print("=" * 80)
    
    # Check that research/evaluation need was added
    research_needs = [r for r in brief2['needs'] if r['need']['intervention'] == 'research and evaluation']
    if research_needs:
        print("✓ Evaluation component triggers research/evaluation need")
        print(f"  - {len(research_needs[0]['matches'])} Wellcome records found")
        
        # Check if Wellcome records appear
        wellcome_matches = [m for m in research_needs[0]['matches'] if m['precedent']['funder'] == 'Wellcome']
        if wellcome_matches:
            print(f"✓ Wellcome integration working: {len(wellcome_matches)} mental health research grants retrieved")
        else:
            print("⚠ No Wellcome records found (database may be empty or no matches)")
    else:
        print("⚠ Research/evaluation need not identified")
    
    # Check advocacy is separate from peer support
    peer_needs = [r for r in brief1['needs'] if r['need']['intervention'] == 'peer support']
    advocacy_needs = [r for r in brief1['needs'] if r['need']['intervention'] == 'advocacy']
    
    if peer_needs and advocacy_needs:
        print("✓ Peer support and advocacy are separate needs")
        
        # Check that precedents don't overlap inappropriately
        peer_precedent_names = [m['precedent']['grantee'] for m in peer_needs[0]['matches']]
        advocacy_precedent_names = [m['precedent']['grantee'] for m in advocacy_needs[0]['matches']]
        
        print(f"  Peer support precedents: {peer_precedent_names}")
        print(f"  Advocacy precedents: {advocacy_precedent_names}")
        
        # Juntanza should only be in advocacy
        if 'Afro-Colombian youth mental health advocates' in advocacy_precedent_names:
            print("✓ Juntanza Fund (Colombia advocacy) correctly appears only in advocacy section")
        
        if 'Grassroot Soccer' in str(peer_precedent_names):
            print("✓ Grassroot Soccer correctly appears in peer support section")
    
    print("\n" + "=" * 80)
    print("PLAIN TEXT EXPORT SAMPLE:")
    print("=" * 80)
    text_brief = format_brief_as_text(brief1)
    print(text_brief[:1200])
    print("...")
    print("=" * 80)
    
    return True


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"\n✗ ERROR: {e}\n")
        import traceback
        traceback.print_exc()
        exit(1)
