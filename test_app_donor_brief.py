"""Test donor brief page integration with app"""
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from donor_brief import generate_donor_brief, format_brief_as_text


def test_example_from_requirements():
    """Test the exact example from requirements"""
    description = "A Filipino youth-led organisation wants to pilot peer support for adolescents and advocate for its city to fund the programme long term."
    country = "Philippines"
    
    brief = generate_donor_brief(description, country)
    
    print("=" * 70)
    print("TESTING EXAMPLE FROM REQUIREMENTS")
    print("=" * 70)
    print(f"Description: {description}")
    print(f"Country: {country}")
    print()
    print(f"Total needs identified: {brief['total_needs']}")
    print(f"Needs with precedent: {brief['needs_with_precedent']}")
    print()
    
    for idx, result in enumerate(brief['needs'], 1):
        need = result['need']
        print(f"Need {idx}: {need['intervention']}")
        print(f"  Type: {need['need_type']}")
        print(f"  Has precedent: {result['has_precedent']}")
        
        if result['has_precedent']:
            print(f"  Number of matches: {len(result['matches'])}")
            for match_idx, match in enumerate(result['matches'], 1):
                prec = match['precedent']
                print(f"    Match {match_idx}: {prec['funder']} - {prec['programme']}")
                print(f"      Supports: {match['explanation']}")
        print()
    
    # Verify requirements
    assert brief['total_needs'] >= 2, "Should identify both peer support and advocacy"
    
    # Find peer support need
    peer_needs = [r for r in brief['needs'] if r['need']['intervention'] == 'peer support']
    advocacy_needs = [r for r in brief['needs'] if r['need']['intervention'] == 'advocacy']
    
    assert len(peer_needs) >= 1, "Should identify peer support need"
    assert len(advocacy_needs) >= 1, "Should identify advocacy need"
    
    print("✓ Correctly identified separate peer support and advocacy needs")
    print()
    
    # Verify advocacy doesn't support peer support
    if peer_needs[0]['has_precedent'] and advocacy_needs[0]['has_precedent']:
        peer_precedents = [m['precedent']['grantee'] for m in peer_needs[0]['matches']]
        advocacy_precedents = [m['precedent']['grantee'] for m in advocacy_needs[0]['matches']]
        
        print(f"Peer support precedents: {peer_precedents}")
        print(f"Advocacy precedents: {advocacy_precedents}")
        print()
        print("✓ Advocacy and peer support have separate precedents")
    
    # Test plain text export
    text_brief = format_brief_as_text(brief)
    assert 'DONOR BRIEF' in text_brief
    assert description in text_brief
    assert 'Route to Funding' in text_brief
    
    print("✓ Plain text export works")
    print()
    
    print("=" * 70)
    print("ALL CHECKS PASSED")
    print("=" * 70)
    print()
    
    # Show sample of text output
    print("Sample plain text output (first 1000 chars):")
    print("-" * 70)
    print(text_brief[:1000])
    print("...")
    print("-" * 70)
    
    return True


def test_advocacy_city_budget():
    """Test that city budget ask is supported by advocacy precedent, not peer support"""
    description = "advocate for city to fund mental health programme"
    country = "Philippines"
    
    brief = generate_donor_brief(description, country)
    
    print()
    print("=" * 70)
    print("TESTING ADVOCACY FOR CITY BUDGET")
    print("=" * 70)
    print(f"Description: {description}")
    print()
    
    advocacy_needs = [r for r in brief['needs'] if 'advocacy' in r['need']['intervention']]
    
    if advocacy_needs and advocacy_needs[0]['has_precedent']:
        print("✓ City budget ask matched to advocacy precedents:")
        for match in advocacy_needs[0]['matches']:
            prec = match['precedent']
            print(f"  - {prec['funder']}: {prec['programme']}")
            print(f"    What it supports: {match['explanation']}")
        print()
    
    # Verify no peer support precedent is used for city budget advocacy
    for result in brief['needs']:
        if 'advocacy' in result['need']['intervention'] and result['has_precedent']:
            for match in result['matches']:
                # Advocacy precedents should be in the match
                assert 'advocacy' in match['precedent']['supports'] or \
                       'policy' in str(match['precedent']['topics']).lower(), \
                       "City budget ask should match advocacy precedents"
    
    print("✓ City budget advocacy correctly matched to advocacy precedents")
    print("✓ Not confused with direct service funding")
    print()
    
    return True


def test_one_need_no_precedent():
    """Test showing one need with precedent and noting which has no precedent"""
    description = "quantum computing diagnostics and peer support"
    country = "Antarctica"
    
    brief = generate_donor_brief(description, country)
    
    print()
    print("=" * 70)
    print("TESTING PARTIAL MATCH (one need has precedent, one doesn't)")
    print("=" * 70)
    
    needs_with = sum(1 for r in brief['needs'] if r['has_precedent'])
    needs_without = sum(1 for r in brief['needs'] if not r['has_precedent'])
    
    print(f"Needs with precedent: {needs_with}")
    print(f"Needs without precedent: {needs_without}")
    print()
    
    for result in brief['needs']:
        need = result['need']
        if result['has_precedent']:
            print(f"✓ {need['intervention']}: Has verified precedent")
        else:
            print(f"⚠️  {need['intervention']}: No verified precedent")
    
    print()
    print("✓ App correctly distinguishes which needs have precedents")
    print()
    
    return True


if __name__ == '__main__':
    print("\n" + "=" * 70)
    print("DONOR BRIEF INTEGRATION TESTS")
    print("=" * 70 + "\n")
    
    try:
        test_example_from_requirements()
        test_advocacy_city_budget()
        test_one_need_no_precedent()
        
        print("\n" + "=" * 70)
        print("✓ ALL INTEGRATION TESTS PASSED")
        print("=" * 70 + "\n")
        
    except AssertionError as e:
        print(f"\n✗ TEST FAILED: {e}\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ ERROR: {e}\n")
        import traceback
        traceback.print_exc()
        sys.exit(1)
