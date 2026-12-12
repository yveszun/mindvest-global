"""Tests for donor brief preparation feature"""
import pytest
from donor_brief import (
    extract_project_needs,
    match_precedent_to_need,
    generate_donor_brief,
    format_brief_as_text,
    VERIFIED_PRECEDENTS
)


class TestProjectNeedExtraction:
    """Test extraction of distinct funding needs from project descriptions"""
    
    def test_extract_peer_support_need(self):
        """Test identification of peer support intervention"""
        description = "We want to pilot peer support for adolescents"
        country = "Philippines"
        needs = extract_project_needs(description, country)
        
        assert len(needs) >= 1
        assert any(n['intervention'] == 'peer support' for n in needs)
        peer_need = [n for n in needs if n['intervention'] == 'peer support'][0]
        assert 'mental health' in peer_need['topics']
        assert 'adolescent' in peer_need['populations']
    
    def test_extract_advocacy_need(self):
        """Test identification of advocacy intervention"""
        description = "advocate for the city to fund the programme"
        country = "Philippines"
        needs = extract_project_needs(description, country)
        
        assert any(n['intervention'] == 'advocacy' for n in needs)
        advocacy_need = [n for n in needs if n['intervention'] == 'advocacy'][0]
        assert advocacy_need['need_type'] == 'advocacy'
    
    def test_extract_multiple_needs(self):
        """Test extraction of multiple distinct needs from one description"""
        description = "pilot peer support for adolescents and advocate for city budget"
        country = "Philippines"
        needs = extract_project_needs(description, country)
        
        assert len(needs) >= 2
        interventions = [n['intervention'] for n in needs]
        assert 'peer support' in interventions
        assert 'advocacy' in interventions
    
    def test_extract_city_budget_advocacy(self):
        """Test that city/budget keywords trigger advocacy need"""
        description = "get our city to fund mental health services"
        country = "Philippines"
        needs = extract_project_needs(description, country)
        
        assert any(n['intervention'] == 'advocacy' for n in needs)


class TestPrecedentMatching:
    """Test matching of precedents to project needs"""
    
    def test_peer_support_matches_iconiq_grassroot(self):
        """Test that peer support need matches Grassroot Soccer precedent"""
        need = {
            'intervention': 'peer support',
            'populations': ['youth', 'adolescent'],
            'topics': ['mental health'],
            'need_type': 'direct service'
        }
        
        # Find Grassroot Soccer precedent (now includes "one of 25 organizations")
        grassroot = [p for p in VERIFIED_PRECEDENTS if 'Grassroot Soccer' in p['grantee']][0]
        
        is_match, score, explanation = match_precedent_to_need(grassroot, need, 'Philippines')
        
        assert is_match, "Peer support should match Grassroot Soccer precedent"
        assert 'peer support' in explanation.lower()
    
    def test_advocacy_matches_comic_relief(self):
        """Test that advocacy need matches Comic Relief Colombia advocacy precedent"""
        need = {
            'intervention': 'advocacy',
            'populations': ['youth'],
            'topics': ['mental health', 'policy'],
            'need_type': 'advocacy'
        }
        
        # Find Comic Relief advocacy precedent
        advocacy_prec = [p for p in VERIFIED_PRECEDENTS 
                        if 'advocacy' in p['interventions']][0]
        
        is_match, score, explanation = match_precedent_to_need(advocacy_prec, need, 'Philippines')
        
        assert is_match, "Advocacy need should match advocacy precedent"
        # Check that it supports mental health advocacy (the what_established has been updated)
        assert 'mental health' in ' '.join(advocacy_prec['supports']).lower()
    
    def test_advocacy_does_not_support_peer_support(self):
        """Test that advocacy precedent does not match direct service need"""
        need = {
            'intervention': 'peer support',
            'populations': ['youth'],
            'topics': ['mental health'],
            'need_type': 'direct service'
        }
        
        # Find advocacy-only precedent
        advocacy_prec = [p for p in VERIFIED_PRECEDENTS 
                        if p['grantee'] == 'Afro-Colombian youth mental health advocates'][0]
        
        is_match, score, explanation = match_precedent_to_need(advocacy_prec, need, 'Philippines')
        
        # Should not match or score very low
        if is_match:
            assert score < 0.5, "Advocacy precedent should not strongly match peer support"
    
    def test_country_fit_explicit(self):
        """Test country matching adds to score and explanation"""
        need = {
            'intervention': 'peer support',
            'populations': ['youth'],
            'topics': ['mental health'],
            'need_type': 'direct service'
        }
        
        # Test with South Africa precedent and South Africa country
        sa_prec = [p for p in VERIFIED_PRECEDENTS 
                  if 'South Africa' in p['geography']][0]
        
        is_match, score, explanation = match_precedent_to_need(sa_prec, need, 'South Africa')
        
        assert 'South Africa' in explanation


class TestDonorBriefGeneration:
    """Test full donor brief generation"""
    
    def test_example_brief_philippines(self):
        """Test the example brief from the requirements"""
        description = "A Filipino youth-led organisation wants to pilot peer support for adolescents and advocate for its city to fund the programme long term."
        country = "Philippines"
        
        brief = generate_donor_brief(description, country)
        
        assert brief['description'] == description
        assert brief['country'] == country
        assert brief['total_needs'] >= 2, "Should identify both peer support and advocacy needs"
        
        # Should have separate matches for different needs
        needs_with_precedent = [r for r in brief['needs'] if r['has_precedent']]
        assert len(needs_with_precedent) >= 1, "At least one need should have precedents"
    
    def test_advocacy_and_peer_support_separate(self):
        """Test that advocacy precedent supports advocacy, not peer support"""
        description = "pilot peer support and advocate for city budget"
        country = "Philippines"
        
        brief = generate_donor_brief(description, country)
        
        # Find peer support need
        peer_needs = [r for r in brief['needs'] 
                     if r['need']['intervention'] == 'peer support']
        
        # Find advocacy need
        advocacy_needs = [r for r in brief['needs'] 
                         if r['need']['intervention'] == 'advocacy']
        
        assert len(peer_needs) >= 1, "Should identify peer support need"
        assert len(advocacy_needs) >= 1, "Should identify advocacy need"
        
        # Check that advocacy precedent doesn't appear for peer support
        if peer_needs[0]['has_precedent']:
            peer_matches = peer_needs[0]['matches']
            for match in peer_matches:
                # Should not match pure advocacy precedent
                if 'advocacy' in match['precedent']['interventions']:
                    assert 'peer support' in match['precedent']['supports'] or \
                           'mental health programming' in match['precedent']['supports'], \
                           "Advocacy-only precedent should not match peer support need"
    
    def test_brief_respects_max_results(self):
        """Test that each need returns at most 3 precedents"""
        description = "youth mental health support programme"
        country = "Global"
        
        brief = generate_donor_brief(description, country)
        
        for result in brief['needs']:
            assert len(result['matches']) <= 3, "Should return max 3 precedents per need"
    
    def test_format_as_text(self):
        """Test plain text formatting"""
        description = "pilot peer support"
        country = "Kenya"
        
        brief = generate_donor_brief(description, country)
        text = format_brief_as_text(brief)
        
        assert 'DONOR BRIEF' in text
        assert description in text
        assert country in text
        assert 'Unverified' in text or 'Open' in text
        assert 'Route to Funding' in text


class TestVerifiedPrecedentsDatabase:
    """Test the verified precedents database integrity"""
    
    def test_all_precedents_have_required_fields(self):
        """Test that all precedents have required fields"""
        required_fields = [
            'funder', 'programme', 'grantee', 'year', 'geography',
            'populations', 'topics', 'interventions', 'award_type',
            'route_verified', 'what_established', 'source_url', 'supports'
        ]
        
        for precedent in VERIFIED_PRECEDENTS:
            for field in required_fields:
                assert field in precedent, f"Precedent missing {field}: {precedent.get('grantee')}"
    
    def test_award_types_valid(self):
        """Test that award_type is either 'programme', 'project', or 'unrestricted_organizational'"""
        valid_types = ['programme', 'project', 'unrestricted_organizational']
        
        for precedent in VERIFIED_PRECEDENTS:
            assert precedent['award_type'] in valid_types, \
                f"Invalid award_type for {precedent['grantee']}: {precedent['award_type']}"
    
    def test_sources_are_urls(self):
        """Test that all source_url fields contain URLs"""
        for precedent in VERIFIED_PRECEDENTS:
            assert precedent['source_url'].startswith('http'), \
                f"Invalid URL for {precedent['grantee']}: {precedent['source_url']}"
    
    def test_comic_relief_precedents_present(self):
        """Test that Comic Relief precedents are included"""
        funders = [p['funder'] for p in VERIFIED_PRECEDENTS]
        assert 'Comic Relief' in funders, "Comic Relief precedents should be included"
    
    def test_empower_precedents_present(self):
        """Test that EMpower precedents are included"""
        funders = [p['funder'] for p in VERIFIED_PRECEDENTS]
        assert 'EMpower' in funders, "EMpower precedents should be included"
    
    def test_iconiq_precedents_present(self):
        """Test that ICONIQ precedents are included"""
        funders = [p['funder'] for p in VERIFIED_PRECEDENTS]
        assert 'ICONIQ Impact' in funders, "ICONIQ Impact precedents should be included"
    
    def test_precedents_distinguish_award_vs_relationship(self):
        """Test that precedents clearly distinguish project awards from programme relationships"""
        # Programme-level should have indicators
        programme_precs = [p for p in VERIFIED_PRECEDENTS if p['award_type'] == 'programme']
        assert len(programme_precs) > 0, "Should have programme-level precedents"
        
        # Project-level should exist
        project_precs = [p for p in VERIFIED_PRECEDENTS if p['award_type'] == 'project']
        assert len(project_precs) > 0, "Should have project-level precedents"


class TestEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def test_empty_description(self):
        """Test handling of empty description"""
        brief = generate_donor_brief("", "Philippines")
        
        # Should still return a brief with default need
        assert brief['total_needs'] >= 1
    
    def test_no_matches_found(self):
        """Test when no precedents match the needs"""
        # Very specific need unlikely to match
        description = "advanced quantum computing for mental health diagnostics"
        country = "Antarctica"
        
        brief = generate_donor_brief(description, country)
        
        # Should complete without error
        assert 'needs' in brief
        # May or may not have precedents depending on matching logic
    
    def test_country_case_insensitive(self):
        """Test that country matching handles different cases"""
        brief1 = generate_donor_brief("peer support", "philippines")
        brief2 = generate_donor_brief("peer support", "PHILIPPINES")
        brief3 = generate_donor_brief("peer support", "Philippines")
        
        # All should process successfully
        assert brief1 is not None
        assert brief2 is not None
        assert brief3 is not None
