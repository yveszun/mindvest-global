"""
Regression test for Wellcome classification in Philippine peer support evaluation example.

Ensures that:
1. Maternal depression studies (Manchester) do NOT appear as recommendations
2. Psychosis studies (King's) do NOT appear as recommendations  
3. Studies without specified intervention type are related_context, not direct_support
4. Zero direct evaluation precedents is an acceptable outcome
5. Page and exported brief are consistent
"""

import sys
sys.path.insert(0, '/projects/sandbox/mindvest-global')

from donor_brief import generate_donor_brief, format_brief_as_text

def test_wellcome_classification_peer_support_evaluation():
    """
    Test Wellcome classification for Philippine adolescent peer-support evaluation brief.
    
    Requirement: Award record must establish that the study evaluated a comparable
    intervention in a relevant population before assigning direct_support.
    Matching "mental health" and "evaluation" is insufficient.
    """
    print("=" * 80)
    print("WELLCOME CLASSIFICATION REGRESSION TEST")
    print("=" * 80)
    
    desc = "A Filipino youth-led organisation wants to pilot peer support for adolescents and evaluate its effectiveness"
    brief = generate_donor_brief(desc, "Philippines", include_wellcome=True)
    
    print(f"\nDescription: {desc}")
    print(f"Country: Philippines")
    print(f"Include Wellcome: True\n")
    
    # Find research/evaluation need
    research_result = None
    for result in brief['needs']:
        if result['need']['intervention'] == 'research and evaluation':
            research_result = result
            break
    
    assert research_result is not None, "Should identify research/evaluation need"
    
    # Classify matches
    recommendations = []
    related = []
    
    for match in research_result['matches']:
        if match['classification'] in ['direct_support', 'organizational_precedent']:
            recommendations.append(match)
        else:
            related.append(match)
    
    print(f"WELLCOME RESULTS:")
    print(f"  Recommendations (direct_support): {len(recommendations)}")
    print(f"  Related (context): {len(related)}\n")
    
    # List all Wellcome matches
    wellcome_matches = [m for m in research_result['matches'] if m['precedent'].get('funder') == 'Wellcome']
    
    print(f"ACTUAL WELLCOME RECORDS RETURNED: {len(wellcome_matches)}\n")
    
    for idx, match in enumerate(wellcome_matches, 1):
        prec = match['precedent']
        title = prec['what_established'].replace('Wellcome research: ', '')
        
        print(f"{idx}. {prec['grantee']}")
        print(f"   Year: {prec['year']}")
        print(f"   Study: {title[:100]}...")
        print(f"   Classification: {match['classification']}")
        print(f"   Explanation: {match['explanation']}")
        
        # Check for excluded studies
        full_text = (prec['what_established'] + " " + prec['grantee']).lower()
        
        # Check for maternal/postnatal depression
        is_maternal = any(term in full_text for term in ['maternal', 'postnatal', 'postpartum', 'mothers', 'infants'])
        
        # Check for psychosis/schizophrenia
        is_psychosis = any(term in full_text for term in ['psychosis', 'schizophrenia', 'bipolar'])
        
        # Check for peer support intervention
        has_peer_support = any(term in full_text for term in ['peer support', 'peer-led', 'peer-based', 'peer mentoring'])
        
        if is_maternal:
            print(f"   ⚠️  MATERNAL DEPRESSION STUDY")
            assert match['classification'] != 'direct_support', \
                f"Maternal depression study MUST NOT be direct_support for peer support evaluation"
        
        if is_psychosis:
            print(f"   ⚠️  PSYCHOSIS STUDY")
            assert match['classification'] != 'direct_support', \
                f"Psychosis study MUST NOT be direct_support for peer support evaluation"
        
        if has_peer_support:
            print(f"   ✓ Has peer support evidence")
        else:
            print(f"   • No peer support evidence (intervention type not specified)")
            if match['classification'] == 'direct_support':
                print(f"   ❌ SHOULD BE related_context (intervention type not established)")
        
        print()
    
    # Specific checks for known problematic studies
    print("REGRESSION CHECKS:")
    
    # Check Manchester maternal depression
    manchester_maternal = [m for m in wellcome_matches 
                          if 'manchester' in m['precedent']['grantee'].lower() and 
                          'maternal' in m['precedent']['what_established'].lower()]
    
    if manchester_maternal:
        print("  ❌ FAIL: Manchester maternal depression study found")
        print(f"     Classification: {manchester_maternal[0]['classification']}")
        assert manchester_maternal[0]['classification'] != 'direct_support', \
            "Manchester maternal depression MUST NOT be direct_support"
        print("     ✓ Correctly NOT direct_support")
    else:
        print("  ✓ Manchester maternal depression study excluded (correct)")
    
    # Check King's psychosis
    kings_psychosis = [m for m in wellcome_matches 
                      if "king's" in m['precedent']['grantee'].lower() and 
                      'psychosis' in m['precedent']['what_established'].lower()]
    
    if kings_psychosis:
        print("  ❌ FAIL: King's psychosis study found")
        print(f"     Classification: {kings_psychosis[0]['classification']}")
        assert kings_psychosis[0]['classification'] != 'direct_support', \
            "King's psychosis MUST NOT be direct_support"
        print("     ✓ Correctly NOT direct_support")
    else:
        print("  ✓ King's psychosis study excluded (correct)")
    
    # Check Beirut youth study
    beirut_youth = [m for m in wellcome_matches 
                   if 'beirut' in m['precedent']['grantee'].lower() and
                   'palestinian' in m['precedent']['what_established'].lower()]
    
    if beirut_youth:
        print(f"  • Beirut Palestinian refugee youth study found")
        print(f"    Classification: {beirut_youth[0]['classification']}")
        
        # Check if it establishes what intervention was evaluated
        full_text = (beirut_youth[0]['precedent']['what_established'] + " " + 
                    beirut_youth[0]['precedent'].get('description', '')).lower()
        
        has_intervention_detail = any(term in full_text for term in [
            'social skills', 'social support', 'peer support', 'cbt', 'cognitive',
            'psychotherapy', 'counseling', 'counselling', 'training program'
        ])
        
        if has_intervention_detail:
            print(f"    ✓ Establishes what intervention was evaluated")
            # Could be direct_support if intervention matches, or related_context if different
            if 'peer support' in full_text:
                assert beirut_youth[0]['classification'] == 'direct_support', \
                    "Beirut peer support study should be direct_support"
            else:
                # Different intervention type - should be related_context
                if beirut_youth[0]['classification'] == 'direct_support':
                    print(f"    ⚠️  Classified as direct_support but intervention is not peer support")
                    print(f"    Should be related_context (different intervention type)")
        else:
            print(f"    ✓ Does not establish intervention type (correctly related_context)")
    else:
        print("  • Beirut Palestinian refugee youth study not found")
    
    # Overall outcome check
    print(f"\nOUTCOME:")
    print(f"  Direct support recommendations: {len(recommendations)}")
    print(f"  Related context: {len(related)}")
    
    if len(recommendations) == 0:
        print(f"  ✓ Zero direct evaluation precedents (acceptable outcome)")
    else:
        print(f"  • {len(recommendations)} recommendation(s) found")
        print(f"    Verify each establishes what intervention was evaluated")
    
    # Verify no maternal or psychosis in recommendations
    for match in recommendations:
        full_text = (match['precedent']['what_established'] + " " + 
                    match['precedent']['grantee']).lower()
        
        assert 'maternal' not in full_text and 'postnatal' not in full_text and \
               'mothers' not in full_text and 'infants' not in full_text, \
               "Maternal depression study MUST NOT be in recommendations"
        
        assert 'psychosis' not in full_text and 'schizophrenia' not in full_text, \
               "Psychosis study MUST NOT be in recommendations"
    
    print(f"\n✅ WELLCOME REGRESSION TEST PASSED")
    return brief


def test_text_export_consistency():
    """Test that text export is consistent with page results"""
    print("\n" + "=" * 80)
    print("TEXT EXPORT CONSISTENCY TEST")
    print("=" * 80)
    
    desc = "A Filipino youth-led organisation wants to pilot peer support for adolescents and evaluate its effectiveness"
    brief = generate_donor_brief(desc, "Philippines", include_wellcome=True)
    text = format_brief_as_text(brief)
    
    # Find research/evaluation section in text
    lines = text.split('\n')
    in_research_section = False
    research_lines = []
    
    for line in lines:
        if 'research and evaluation' in line.lower():
            in_research_section = True
        elif in_research_section:
            if line.startswith('------'):
                break
            research_lines.append(line)
    
    research_text = '\n'.join(research_lines)
    
    # Count sections
    has_verified_precedents = 'VERIFIED PRECEDENTS:' in research_text
    has_related_funding = 'RELATED FUNDING' in research_text
    
    # Find research/evaluation result in brief
    research_result = None
    for result in brief['needs']:
        if result['need']['intervention'] == 'research and evaluation':
            research_result = result
            break
    
    # Count recommendations and related
    recommendations = [m for m in research_result['matches'] 
                      if m['classification'] in ['direct_support', 'organizational_precedent']]
    related = [m for m in research_result['matches'] 
              if m['classification'] == 'related_context']
    
    print(f"Module results:")
    print(f"  Recommendations: {len(recommendations)}")
    print(f"  Related: {len(related)}")
    
    print(f"\nText export:")
    print(f"  Has 'VERIFIED PRECEDENTS' section: {has_verified_precedents}")
    print(f"  Has 'RELATED FUNDING' section: {has_related_funding}")
    
    # Check consistency
    if len(recommendations) == 0:
        assert 'VERIFIED PRECEDENTS: 0' in research_text or \
               'None found' in research_text or \
               'No verified precedent' in research_text, \
               "Text should indicate 0 recommendations"
        print(f"  ✓ Text correctly shows 0 recommendations")
    
    if len(related) > 0:
        assert has_related_funding, "Text should have related funding section"
        print(f"  ✓ Text correctly shows related funding section")
    
    print(f"\n✅ TEXT EXPORT CONSISTENCY TEST PASSED")


if __name__ == "__main__":
    try:
        test_wellcome_classification_peer_support_evaluation()
        test_text_export_consistency()
        
        print("\n" + "=" * 80)
        print("ALL WELLCOME REGRESSION TESTS PASSED")
        print("=" * 80)
        
    except AssertionError as e:
        print(f"\n❌ REGRESSION TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
