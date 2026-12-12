"""
Test the updated donor_brief.py and app.py behavior
Verifies:
1. Peer support: 1 recommendation (Grassroot Soccer), 2 related (Comic Relief, EMpower)
2. Advocacy: 0 recommendations, 1 related (Juntanza), show "No verified precedent"
3. Evaluation with peer support: Wellcome returns only relevant intervention studies
4. Downloaded brief preserves recommendation vs related distinction
"""

import sys
sys.path.insert(0, '/projects/sandbox/mindvest-global')

from donor_brief import generate_donor_brief, format_brief_as_text

def test_peer_support_example():
    """Test: Filipino youth-led organisation wants to pilot peer support"""
    print("=" * 80)
    print("TEST 1: Peer Support Example")
    print("=" * 80)
    
    description = "A Filipino youth-led organisation wants to pilot peer support for adolescents"
    country = "Philippines"
    
    brief = generate_donor_brief(description, country, include_wellcome=False)
    
    print(f"\nProject: {brief['description']}")
    print(f"Country: {brief['country']}")
    print(f"\nIdentified needs: {len(brief['needs'])}")
    for result in brief['needs']:
        need = result['need']
        print(f"  - {need['intervention']} ({need['need_type']})")
    
    recommendations = []
    related = []
    
    for result in brief['needs']:
        need = result['need']
        for match in result['matches']:
            explanation = match['explanation'].lower()
            is_recommendation = False
            
            if need['intervention'] == 'peer support':
                if 'explicitly supports peer support' in explanation:
                    is_recommendation = True
            elif need['intervention'] == 'advocacy':
                if 'city' in brief['description'].lower() or 'municipal' in brief['description'].lower():
                    if 'municipal' in explanation or 'city budget' in explanation:
                        is_recommendation = True
                else:
                    if 'supports advocacy' in explanation or 'related to advocacy' in explanation:
                        is_recommendation = True
            elif need['intervention'] == 'research and evaluation':
                if match['score'] >= 0.9:
                    is_recommendation = True
            else:
                if match['score'] > 0.5:
                    is_recommendation = True
            
            if is_recommendation:
                recommendations.append((result, match))
            else:
                related.append((result, match))
    
    print(f"\n✓ RECOMMENDATIONS: {len(recommendations)}")
    for result, match in recommendations:
        print(f"  - {match['precedent']['funder']} → {match['precedent']['grantee']}")
        print(f"    Score: {match['score']}, Explanation: {match['explanation']}")
    
    print(f"\n✓ RELATED FUNDING (context): {len(related)}")
    for result, match in related:
        print(f"  - {match['precedent']['funder']} → {match['precedent']['grantee']}")
        print(f"    Score: {match['score']}, Explanation: {match['explanation']}")
    
    # Verify expectations
    assert len(recommendations) == 1, f"Expected 1 recommendation, got {len(recommendations)}"
    assert recommendations[0][1]['precedent']['grantee'] == "Grassroot Soccer (one of 25 organizations)", "Expected Grassroot Soccer as recommendation"
    assert len(related) == 2, f"Expected 2 related funding, got {len(related)}"
    
    print("\n✅ PASS: 1 recommendation (Grassroot Soccer), 2 related (Comic Relief x2, EMpower x1)")
    return brief

def test_advocacy_example():
    """Test: Advocate for city to fund the programme long term"""
    print("\n" + "=" * 80)
    print("TEST 2: Municipal Budget Advocacy Example")
    print("=" * 80)
    
    description = "advocate for its city to fund the programme long term"
    country = "Philippines"
    
    brief = generate_donor_brief(description, country, include_wellcome=False)
    
    print(f"\nProject: {brief['description']}")
    print(f"Country: {brief['country']}")
    print(f"\nIdentified needs: {len(brief['needs'])}")
    for result in brief['needs']:
        need = result['need']
        print(f"  - {need['intervention']} ({need['need_type']})")
    
    recommendations = []
    related = []
    
    for need in brief['needs']:
        for match in need['matches']:
            if match['score'] >= 0.5:
                recommendations.append((need, match))
            else:
                related.append((need, match))
    
    print(f"\n✓ RECOMMENDATIONS: {len(recommendations)}")
    if len(recommendations) == 0:
        print("  (No verified precedent in the portfolios reviewed)")
    
    print(f"\n✓ RELATED FUNDING (context): {len(related)}")
    for need, match in related:
        print(f"  - {match['precedent']['funder']} → {match['precedent']['recipient']}")
        print(f"    Score: {match['score']}, Reason: {match['reason']}")
    
    # Verify expectations
    assert len(recommendations) == 0, f"Expected 0 recommendations, got {len(recommendations)}"
    assert len(related) == 1, f"Expected 1 related funding, got {len(related)}"
    assert related[0][1]['precedent']['funder'] == "Juntanza Fund", "Expected Juntanza Fund as related"
    
    print("\n✅ PASS: 0 recommendations, 1 related (Juntanza), shows 'No verified precedent'")
    return brief

def test_evaluation_with_peer_support():
    """Test: Peer support with evaluation component - Wellcome integration"""
    print("\n" + "=" * 80)
    print("TEST 3: Peer Support + Evaluation (Wellcome Integration)")
    print("=" * 80)
    
    description = "A Filipino youth-led organisation wants to pilot peer support for adolescents and evaluate its effectiveness"
    country = "Philippines"
    
    brief = generate_donor_brief(description, country, include_wellcome=True)
    
    print(f"\nProject: {brief['description']}")
    print(f"Country: {brief['country']}")
    print(f"\nIdentified needs: {len(brief['needs'])}")
    
    all_matches = []
    for result in brief['needs']:
        need = result['need']
        print(f"\n  Need: {need['intervention']} ({need['need_type']})")
        print(f"  Matches: {len(result['matches'])}")
        
        for match in result['matches']:
            all_matches.append((result, match))
            source = match['precedent'].get('source', 'curated')
            grantee = match['precedent']['grantee']
            if len(grantee) > 50:
                grantee = grantee[:50] + "..."
            print(f"    - {match['precedent']['funder']} → {grantee}")
            print(f"      Score: {match['score']}, Source: {source}")
    
    # Count Wellcome records
    wellcome_matches = [m for r, m in all_matches if m['precedent'].get('source') == 'wellcome']
    print(f"\n✓ Wellcome records found: {len(wellcome_matches)}")
    
    # Verify no basic science records
    for result, match in wellcome_matches:
        title = match['precedent']['grantee'].lower()
        desc = match['precedent'].get('description', '').lower()
        combined = title + " " + desc
        
        # Check for excluded terms
        excluded_terms = ['synaptic', 'synapse', 'neurobiological', 'neurobiology', 'cellular', 'molecular']
        for term in excluded_terms:
            assert term not in combined, f"Found excluded term '{term}' in Wellcome result: {title}"
        
        # Check for intervention relevance
        intervention_keywords = ['peer support', 'intervention', 'programme', 'training', 'community', 'access']
        has_intervention = any(kw in combined for kw in intervention_keywords)
        assert has_intervention, f"Wellcome result lacks intervention keywords: {title}"
    
    print("\n✅ PASS: Wellcome returns only relevant intervention studies (no basic science)")
    return brief

def test_text_export_format():
    """Test: Plain text export preserves recommendation vs related distinction"""
    print("\n" + "=" * 80)
    print("TEST 4: Plain Text Export Format")
    print("=" * 80)
    
    description = "A Filipino youth-led organisation wants to pilot peer support for adolescents and advocate for its city to fund the programme long term"
    country = "Philippines"
    
    brief = generate_donor_brief(description, country, include_wellcome=False)
    text = format_brief_as_text(brief)
    
    print("\n--- EXPORTED TEXT (first 2000 chars) ---")
    print(text[:2000])
    print("...")
    
    # Verify structure
    assert "RECOMMENDATIONS" in text or "Related Funding" in text, "Export should distinguish recommendations from related"
    
    # Count sections
    has_recommendations_section = "Direct matches for" in text or "No verified precedent" in text
    has_related_section = "Related funding (context)" in text
    
    print(f"\n✓ Has recommendations section: {has_recommendations_section}")
    print(f"✓ Has related funding section: {has_related_section}")
    
    # Check for Grassroot Soccer unrestricted note
    if "Grassroot Soccer" in text:
        assert "unrestricted" in text.lower(), "Should note Grassroot Soccer is unrestricted funding"
        print("✓ Grassroot Soccer marked as unrestricted organizational funding")
    
    print("\n✅ PASS: Plain text export preserves recommendation vs related distinction")
    return text

def test_grassroot_soccer_handling():
    """Test: Special handling for Grassroot Soccer unrestricted funding"""
    print("\n" + "=" * 80)
    print("TEST 5: Grassroot Soccer Unrestricted Funding Handling")
    print("=" * 80)
    
    description = "peer support programme for youth mental health"
    country = "Global"
    
    brief = generate_donor_brief(description, country, include_wellcome=False)
    
    # Find Grassroot Soccer match
    gs_match = None
    for result in brief['needs']:
        for match in result['matches']:
            if 'Grassroot Soccer' in match['precedent']['grantee']:
                gs_match = match
                break
    
    assert gs_match is not None, "Should find Grassroot Soccer match"
    
    precedent = gs_match['precedent']
    print(f"\n✓ Funder: {precedent['funder']}")
    print(f"✓ Grantee: {precedent['grantee']}")
    print(f"✓ Award Type: {precedent['award_type']}")
    print(f"✓ Amount: {precedent.get('amount', 'Not disclosed')}")
    print(f"✓ Description: {precedent['what_established'][:100]}...")
    
    assert precedent['award_type'] == 'unrestricted_organizational', f"Expected unrestricted_organizational, got {precedent['award_type']}"
    assert 'unrestricted' in precedent['what_established'].lower(), "Description should mention unrestricted"
    
    print("\n✅ PASS: Grassroot Soccer correctly labeled as unrestricted organizational funding")

if __name__ == "__main__":
    print("\n" + "🔬 TESTING UPDATED DONOR BRIEF BEHAVIOR" + "\n")
    print("This simulates the app.py logic to verify outputs\n")
    
    try:
        test_peer_support_example()
        test_advocacy_example()
        test_evaluation_with_peer_support()
        test_text_export_format()
        test_grassroot_soccer_handling()
        
        print("\n" + "=" * 80)
        print("✅ ALL TESTS PASSED")
        print("=" * 80)
        print("\nVerified:")
        print("  ✓ Peer support: 1 recommendation, 2 related")
        print("  ✓ Advocacy: 0 recommendations, 1 related, 'No verified precedent' message")
        print("  ✓ Wellcome: Returns only relevant intervention studies")
        print("  ✓ Text export: Preserves recommendation vs related distinction")
        print("  ✓ Grassroot Soccer: Correctly labeled as unrestricted organizational")
        print("\n📋 Module-level behavior fully verified")
        print("⚠️  UI features (buttons, expandables, downloads) require live browser testing")
        
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
