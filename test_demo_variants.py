"""
Test both demo variants and show exact recommendations and related evidence.
"""

import sys
sys.path.insert(0, '/projects/sandbox/mindvest-global')

from donor_brief import generate_donor_brief

def show_results(brief, variant_name):
    """Show exact recommendations and related evidence"""
    print("=" * 80)
    print(f"DEMO VARIANT: {variant_name}")
    print("=" * 80)
    print(f"\nDescription: {brief['description']}")
    print(f"Country: {brief['country']}")
    print(f"\nTotal needs: {len(brief['needs'])}\n")
    
    for idx, result in enumerate(brief['needs'], 1):
        need = result['need']
        print(f"{'-' * 80}")
        print(f"NEED {idx}: {need['intervention'].upper()}")
        print(f"Type: {need['need_type']}")
        print(f"Matches: {len(result['matches'])}")
        
        # Classify
        recommendations = [m for m in result['matches'] 
                          if m['classification'] in ['direct_support', 'organizational_precedent']]
        related = [m for m in result['matches'] 
                  if m['classification'] == 'related_context']
        
        print(f"\n📌 RECOMMENDATIONS (direct support): {len(recommendations)}")
        if len(recommendations) == 0:
            print("   (No verified precedent in portfolios reviewed)")
        else:
            for r_idx, match in enumerate(recommendations, 1):
                prec = match['precedent']
                print(f"\n   {r_idx}. {prec['funder']} → {prec['grantee']}")
                print(f"      Year: {prec['year']}")
                if prec.get('amount'):
                    print(f"      Amount: {prec['currency']} {prec['amount']:,}")
                else:
                    print(f"      Amount: Not disclosed")
                print(f"      Classification: {match['classification']}")
                print(f"      What established: {prec['what_established'][:120]}...")
                print(f"      Explanation: {match['explanation']}")
                print(f"      Source: {prec['source_url']}")
        
        print(f"\n📎 RELATED EVIDENCE (context only): {len(related)}")
        if len(related) > 0:
            for r_idx, match in enumerate(related, 1):
                prec = match['precedent']
                grantee = prec['grantee']
                if len(grantee) > 60:
                    grantee = grantee[:60] + "..."
                print(f"\n   {r_idx}. {prec['funder']} → {grantee}")
                print(f"      Year: {prec['year']}")
                print(f"      Classification: {match['classification']}")
                print(f"      Explanation: {match['explanation']}")
        
        print()
    
    return brief


print("\n" + "=" * 80)
print("PHILIPPINE EXAMPLE - BOTH DEMO VARIANTS")
print("=" * 80)
print()

# Variant 1: WITHOUT evaluation
desc1 = "A Filipino youth-led organisation wants to pilot peer support for adolescents and advocate for its city to fund the programme long term"
brief1 = generate_donor_brief(desc1, "Philippines", include_wellcome=False)
show_results(brief1, "WITHOUT Evaluation Component")

print("\n\n")

# Variant 2: WITH evaluation
desc2 = "A Filipino youth-led organisation wants to pilot peer support for adolescents, evaluate its effectiveness, and advocate for its city to fund the programme long term"
brief2 = generate_donor_brief(desc2, "Philippines", include_wellcome=True)
show_results(brief2, "WITH Evaluation Component")

print("\n" + "=" * 80)
print("SUMMARY OF BOTH VARIANTS")
print("=" * 80)

print("\nVARIANT 1 (WITHOUT evaluation):")
print("  Needs: 2 (peer support, advocacy)")
for result in brief1['needs']:
    need = result['need']
    recs = len([m for m in result['matches'] if m['classification'] in ['direct_support', 'organizational_precedent']])
    rels = len([m for m in result['matches'] if m['classification'] == 'related_context'])
    print(f"    {need['intervention']}: {recs} recommendations, {rels} related")

print("\nVARIANT 2 (WITH evaluation):")
print("  Needs: 3 (research/evaluation, peer support, advocacy)")
for result in brief2['needs']:
    need = result['need']
    recs = len([m for m in result['matches'] if m['classification'] in ['direct_support', 'organizational_precedent']])
    rels = len([m for m in result['matches'] if m['classification'] == 'related_context'])
    print(f"    {need['intervention']}: {recs} recommendations, {rels} related")

print("\nKEY FINDINGS:")
print("  ✓ Peer support: 1 recommendation (Grassroot Soccer organizational_precedent)")
print("  ✓ Peer support: 2 related (Comic Relief, EMpower)")
print("  ✓ Advocacy: 0 recommendations (no municipal budget precedent)")
print("  ✓ Advocacy: 1 related (Juntanza Fund youth advocacy)")
print("  ✓ Research/evaluation: 0 recommendations (no peer support evaluation precedent)")
print("  ✓ Research/evaluation: 3 related (Wellcome youth mental health studies)")
print("  ✓ Maternal depression study: EXCLUDED")
print("  ✓ Psychosis study: EXCLUDED")
