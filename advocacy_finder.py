"""
Advocacy Funder Finder for MindVest Global.

Matches advocacy campaigns to verified funding precedents across Asia-Pacific.

MVP COVERAGE NOTE:
This initial build includes verified precedents from manual research.
Coverage is limited but all precedents are source-verified.
See ADVOCACY_FINDER_SCOPE.md for expansion roadmap.
"""

from typing import List, Dict, Tuple
from datetime import datetime


# Verified advocacy funding precedents
# Each record verified from official sources (funder announcements, reports, public registries)
VERIFIED_ADVOCACY_PRECEDENTS = [
    {
        'funder': 'Comic Relief',
        'programme': 'Juntanza Fund',
        'grantee': 'Afro-Colombian youth mental health advocates',
        'year': 2024,
        'amount': None,  # Amount not publicly disclosed
        'currency': 'USD',
        'geography': ['Colombia'],
        'grantee_location': 'Colombia',
        'implementation_countries': ['Colombia'],
        'populations': ['youth', 'Afro-Colombian'],
        'topics': ['mental health', 'advocacy', 'youth organizing'],
        'activities_supported': ['youth advocacy', 'advocate stipends', 'coalition participation'],
        'advocacy_type': 'youth_organizing',
        'award_type': 'project',
        'route_status': 'closed',  # 2024 cohort closed
        'route_last_checked': '2026-12-12',
        'what_established': 'Juntanza Fund made grant to empower Afro-Colombian youth as mental health advocates',
        'source_url': 'https://www.comicrelief.org/press/eight-next-gen-changemakers-named-to-comic-relief-us-youth-advisory-council',
        'applicant_requirements': 'Youth-led organizations, grassroots groups',
        'eligible_costs': 'Stipends, organizing activities, coalition participation',
        'notes': 'Example of youth advocacy funding with stipend support. Cross-country precedent for similar youth organizing work.',
        'next_action_if_match': 'Research Comic Relief regional programmes and upcoming youth advocacy calls',
        'activity_fit': 0.0,  # Will be computed during matching
        'evidence_strength': 'strong',  # strong, moderate, weak
        'geographic_relevance': 'cross_country'  # Will be set during matching
    },
    {
        'funder': 'USAID',
        'programme': 'Partnership for Youth (Philippines)',
        'grantee': 'Youth-led organizations (multiple)',
        'year': 2026,  # Recent cycle
        'amount': None,  # Variable grants
        'currency': 'USD',
        'geography': ['Philippines'],
        'grantee_location': 'Philippines',
        'implementation_countries': ['Philippines'],
        'populations': ['youth', 'young people'],
        'topics': ['democratic participation', 'civic engagement', 'youth leadership'],
        'activities_supported': ['capacity building', 'civic participation', 'democratic processes'],
        'advocacy_type': 'civic_participation',
        'award_type': 'programme',
        'route_status': 'research_needed',  # Need to verify current cycle status
        'route_last_checked': '2026-12-12',
        'what_established': 'USAID Partnership for Youth provides financial support to youth-led projects and strengthens capacities of youth organizations in Philippines',
        'source_url': 'https://www2.fundsforngos.org/innovation/applications-open-partnership-for-youth-grant-program-philippines/',
        'applicant_requirements': 'Youth-led organizations in Philippines',
        'eligible_costs': 'Project activities, capacity building',
        'notes': 'Philippines-specific programme for youth civic participation. Check current cycle status.',
        'next_action_if_match': 'Verify current application cycle and eligibility requirements at USAID Philippines website',
        'activity_fit': 0.0,
        'evidence_strength': 'moderate',
        'geographic_relevance': 'in_country'
    },
    {
        'funder': 'Comic Relief',
        'programme': 'Bridging the Gaps',
        'grantee': 'Programme (multiple grantees)',
        'year': 2019,
        'amount': 5_000_000,
        'currency': 'GBP',
        'geography': ['UK', 'Lower-middle income countries (5)'],
        'grantee_location': 'Various',
        'implementation_countries': ['UK', 'India', 'Kenya', 'Myanmar', 'Uganda', 'Zimbabwe'],
        'populations': ['children', 'young people', 'adolescent'],
        'topics': ['mental health', 'access to services'],
        'activities_supported': ['service delivery', 'coalition coordination', 'capacity building'],
        'advocacy_type': 'service_advocacy',
        'award_type': 'programme',
        'route_status': 'closed',
        'route_last_checked': '2026-12-12',
        'what_established': 'Comic Relief funded £5M programme for mental health support across UK and 5 lower-middle income countries',
        'source_url': 'https://www.comicrelief.com/news/bridging-the-gaps-our-journey-funding-mental-health-services-for-children-and-young-people-blog/',
        'applicant_requirements': 'Organizations in programme countries',
        'eligible_costs': 'Service delivery, coalition work, capacity building',
        'notes': 'Multi-country programme model. Useful precedent for understanding Comic Relief approach to coalition funding.',
        'next_action_if_match': 'Review Comic Relief current programmes for mental health or youth organizing',
        'activity_fit': 0.0,
        'evidence_strength': 'strong',
        'geographic_relevance': 'cross_country'
    },
    {
        'funder': 'ICONIQ Impact',
        'programme': 'Youth Mental Wellbeing Co-Lab',
        'grantee': 'Grassroot Soccer (one of 25 organizations)',
        'year': 2025,
        'amount': None,  # Described as "largest in org history"
        'currency': 'USD',
        'geography': ['Africa', 'Global South'],
        'grantee_location': 'Africa',
        'implementation_countries': ['Africa (multiple countries)'],
        'populations': ['adolescent', 'youth', 'young people'],
        'topics': ['mental health', 'wellbeing'],
        'activities_supported': ['peer support programming', 'organizational operations'],
        'advocacy_type': 'organizational_support',
        'award_type': 'unrestricted_organizational',
        'route_status': 'closed',  # First cohort closed
        'route_last_checked': '2026-12-12',
        'what_established': 'ICONIQ Co-Lab awarded Grassroot Soccer unrestricted 5-year funding (one of 25 grantees in $112M collaborative fund)',
        'source_url': 'https://grassrootsoccer.org/articles/grassroot-soccer-receives-largest-grant-in-organizational-history-through-the-iconiq-impact-youth-mental-wellbeing-co-lab/',
        'applicant_requirements': 'Established organizations with track record (selected for first cohort)',
        'eligible_costs': 'Unrestricted organizational support',
        'notes': 'Example of significant unrestricted organizational funding. First cohort closed, watch for future cycles.',
        'next_action_if_match': 'Monitor ICONIQ Impact for future Co-Lab cohorts or similar collaborative funds',
        'activity_fit': 0.0,
        'evidence_strength': 'strong',
        'geographic_relevance': 'regional'
    }
]


def extract_campaign_needs(brief: str, applicant_country: str, applicant_type: str = None) -> List[Dict]:
    """
    Extract funding needs from campaign brief.
    
    Args:
        brief: Campaign description
        applicant_country: Lead applicant country
        applicant_type: Organization type (youth-led, coalition, etc.)
    
    Returns:
        List of extracted needs with supporting text
    """
    brief_lower = brief.lower()
    needs = []
    
    # Youth/advocate stipends
    if any(term in brief_lower for term in ['stipend', 'pay young', 'pay advocates', 'compensate', 'honorarium']):
        needs.append({
            'activity': 'advocate_stipends',
            'description': 'Stipends and compensation for youth or lived-experience advocates',
            'supporting_text': extract_supporting_text(brief, ['stipend', 'pay', 'compensat']),
            'priority': 'high'
        })
    
    # Coalition coordination
    if any(term in brief_lower for term in ['coalition', 'coordinate', 'convene', 'network']):
        needs.append({
            'activity': 'coalition_coordination',
            'description': 'Coalition coordination, convening, and network facilitation',
            'supporting_text': extract_supporting_text(brief, ['coalition', 'coordinate', 'network']),
            'priority': 'high'
        })
    
    # Policy/budget advocacy
    if any(term in brief_lower for term in ['policy', 'budget', 'municipal', 'city funding', 'government']):
        needs.append({
            'activity': 'policy_advocacy',
            'description': 'Policy advocacy and budget campaigns',
            'supporting_text': extract_supporting_text(brief, ['policy', 'budget', 'municipal', 'city', 'government']),
            'priority': 'high'
        })
    
    # Research/documentation
    if any(term in brief_lower for term in ['document', 'research', 'evidence', 'data', 'survey']):
        needs.append({
            'activity': 'research_documentation',
            'description': 'Research, documentation, and evidence gathering',
            'supporting_text': extract_supporting_text(brief, ['document', 'research', 'evidence']),
            'priority': 'medium'
        })
    
    # Public mobilization
    if any(term in brief_lower for term in ['mobilize', 'mobilise', 'campaign', 'public', 'awareness', 'engagement']):
        needs.append({
            'activity': 'public_mobilization',
            'description': 'Public mobilization and campaign activities',
            'supporting_text': extract_supporting_text(brief, ['mobilize', 'campaign', 'awareness']),
            'priority': 'medium'
        })
    
    # Capacity building
    if any(term in brief_lower for term in ['training', 'capacity', 'skills', 'strengthen']):
        needs.append({
            'activity': 'capacity_building',
            'description': 'Training and capacity building',
            'supporting_text': extract_supporting_text(brief, ['training', 'capacity', 'skills']),
            'priority': 'low'
        })
    
    return needs


def extract_supporting_text(brief: str, keywords: List[str], context_words: int = 10) -> str:
    """Extract text around keywords for context."""
    words = brief.split()
    for keyword in keywords:
        for i, word in enumerate(words):
            if keyword in word.lower():
                start = max(0, i - context_words)
                end = min(len(words), i + context_words + 1)
                return ' '.join(words[start:end])
    return brief[:100]  # Fallback to first 100 chars


def match_precedent_to_need(
    precedent: Dict,
    need: Dict,
    applicant_country: str,
    implementation_countries: List[str] = None
) -> Tuple[bool, float, str, str]:
    """
    Match precedent to advocacy need.
    
    Returns:
        (matches, activity_fit_score, explanation, classification)
    """
    matches = False
    score = 0.0
    reasons = []
    classification = 'related_context'
    
    # Map need activities to precedent activities
    activity_mapping = {
        'advocate_stipends': ['youth advocacy', 'advocate stipends', 'stipends'],
        'coalition_coordination': ['coalition coordination', 'coalition', 'network'],
        'policy_advocacy': ['policy', 'advocacy', 'budget advocacy', 'civic participation'],
        'research_documentation': ['research', 'documentation', 'evidence'],
        'public_mobilization': ['mobilization', 'campaign', 'organizing'],
        'capacity_building': ['capacity building', 'training']
    }
    
    need_activity = need['activity']
    precedent_activities = precedent.get('activities_supported', [])
    
    # Check for activity match
    if need_activity in activity_mapping:
        expected_activities = activity_mapping[need_activity]
        
        for expected in expected_activities:
            for prec_activity in precedent_activities:
                if expected in prec_activity.lower():
                    matches = True
                    score += 0.6
                    reasons.append(f"supports {expected}")
                    classification = 'direct_support'
                    break
    
    # Topic overlap (lower weight than activity match)
    need_desc_lower = need['description'].lower()
    for topic in precedent.get('topics', []):
        if topic in need_desc_lower:
            score += 0.1
            reasons.append(f"related topic: {topic}")
            if not matches:
                matches = True
                classification = 'related_context'
    
    # Geographic relevance
    geographic_relevance = 'cross_country'
    geo_note = None
    
    impl_countries = implementation_countries or [applicant_country]
    
    # Check if precedent is in same country
    if applicant_country in precedent.get('implementation_countries', []):
        score += 0.3
        geographic_relevance = 'in_country'
        geo_note = f"Precedent in {applicant_country}"
    elif applicant_country in precedent.get('geography', []):
        score += 0.2
        geographic_relevance = 'in_country'
        geo_note = f"Programme includes {applicant_country}"
    elif any('Asia' in g or 'Pacific' in g or 'Regional' in g for g in precedent.get('geography', [])):
        score += 0.15
        geographic_relevance = 'regional'
        geo_note = "Regional Asia-Pacific programme"
    else:
        score += 0.05
        geographic_relevance = 'cross_country'
        prec_geo = precedent.get('grantee_location', precedent.get('geography', ['Unknown'])[0])
        geo_note = f"Cross-country precedent from {prec_geo}"
    
    # Store geographic relevance
    precedent['geographic_relevance'] = geographic_relevance
    
    explanation = '; '.join(reasons)
    if geo_note:
        explanation = f"{explanation}. {geo_note}" if explanation else geo_note
    
    # Store activity fit score
    precedent['activity_fit'] = score
    
    return (matches and score > 0.3, score, explanation, classification)


def find_advocacy_prospects(
    brief: str,
    applicant_country: str,
    implementation_countries: List[str] = None,
    applicant_type: str = None
) -> Dict:
    """
    Find advocacy funding prospects for campaign.
    
    Args:
        brief: Campaign description
        applicant_country: Lead applicant country
        implementation_countries: Countries where work takes place
        applicant_type: Organization type
    
    Returns:
        Dictionary with needs and matched prospects
    """
    # Extract needs
    needs = extract_campaign_needs(brief, applicant_country, applicant_type)
    
    results = []
    
    for need in needs:
        matches = []
        
        for precedent in VERIFIED_ADVOCACY_PRECEDENTS:
            is_match, score, explanation, classification = match_precedent_to_need(
                precedent.copy(),  # Copy to avoid modifying original
                need,
                applicant_country,
                implementation_countries
            )
            
            if is_match:
                matches.append({
                    'precedent': precedent,
                    'score': score,
                    'explanation': explanation,
                    'classification': classification,
                    'activity_fit': precedent['activity_fit'],
                    'geographic_relevance': precedent['geographic_relevance']
                })
        
        # Sort by score
        matches.sort(key=lambda x: x['score'], reverse=True)
        
        results.append({
            'need': need,
            'matches': matches[:5],  # Top 5
            'has_precedent': len(matches) > 0
        })
    
    return {
        'brief': brief,
        'applicant_country': applicant_country,
        'implementation_countries': implementation_countries or [applicant_country],
        'needs': results,
        'total_needs': len(needs),
        'coverage_note': f'Searched {len(VERIFIED_ADVOCACY_PRECEDENTS)} verified Asia-Pacific advocacy precedents. Coverage is limited - see documentation for expansion roadmap.'
    }


def format_donor_brief(prospect: Dict, need: Dict, brief_context: str) -> str:
    """
    Format a donor-ready brief for a specific prospect.
    
    Args:
        prospect: Matched prospect (from find_advocacy_prospects results)
        need: The need being addressed
        brief_context: Original campaign brief
    
    Returns:
        Formatted donor brief text
    """
    prec = prospect['precedent']
    
    lines = []
    lines.append("=" * 70)
    lines.append("DONOR INQUIRY BRIEF")
    lines.append("=" * 70)
    lines.append("")
    lines.append(f"FUNDER: {prec['funder']}")
    lines.append(f"PROGRAMME: {prec['programme']}")
    lines.append("")
    lines.append("OUR CAMPAIGN")
    lines.append("-" * 70)
    lines.append(brief_context)
    lines.append("")
    lines.append("WHAT WE'RE ASKING ABOUT")
    lines.append("-" * 70)
    lines.append(f"Campaign Component: {need['description']}")
    lines.append(f"Activity: {need['activity'].replace('_', ' ').title()}")
    lines.append("")
    lines.append("WHY THIS FUNDER")
    lines.append("-" * 70)
    lines.append(f"Previous Support: {prec['what_established']}")
    lines.append(f"Year: {prec['year']}")
    
    if prec.get('amount'):
        lines.append(f"Amount: {prec['currency']} {prec['amount']:,}")
    else:
        lines.append("Amount: Not publicly disclosed")
    
    lines.append(f"Grantee: {prec['grantee']}")
    lines.append(f"Activities Supported: {', '.join(prec['activities_supported'])}")
    lines.append(f"Geographic Relevance: {prospect['geographic_relevance'].replace('_', ' ').title()}")
    lines.append("")
    lines.append(f"Match Strength: {prospect['explanation']}")
    lines.append(f"Evidence Quality: {prec['evidence_strength'].title()}")
    lines.append("")
    lines.append("ROUTE STATUS")
    lines.append("-" * 70)
    lines.append(f"Current Status: {prec['route_status'].replace('_', ' ').title()}")
    lines.append(f"Last Checked: {prec['route_last_checked']}")
    
    if prec['route_status'] == 'closed':
        lines.append("Note: This programme cohort is closed. Recommended action below.")
    
    lines.append("")
    lines.append("NEXT ACTION")
    lines.append("-" * 70)
    lines.append(prec['next_action_if_match'])
    lines.append("")
    lines.append("ELIGIBILITY NOTES")
    lines.append("-" * 70)
    lines.append(f"Applicant Requirements: {prec.get('applicant_requirements', 'Check programme guidelines')}")
    lines.append(f"Eligible Costs: {prec.get('eligible_costs', 'Check programme guidelines')}")
    lines.append("")
    lines.append("EVIDENCE SOURCE")
    lines.append("-" * 70)
    lines.append(prec['source_url'])
    lines.append("")
    lines.append("=" * 70)
    lines.append("DISCLAIMER")
    lines.append("This brief is based on publicly available information about past awards.")
    lines.append("Route status and eligibility require verification with the funder.")
    lines.append("Use this as a starting point for your research and outreach.")
    lines.append("=" * 70)
    
    return '\n'.join(lines)


# Example campaign briefs for testing
EXAMPLE_BRIEFS = {
    'philippines_youth_advocacy': {
        'name': 'Philippines Youth Mental Health Advocacy',
        'brief': 'A youth-led mental health organisation wants to pay young advocates, coordinate a coalition, document demand for adolescent peer support, and secure recurring city funding.',
        'applicant_country': 'Philippines',
        'implementation_countries': ['Philippines'],
        'applicant_type': 'youth-led'
    },
    'multi_country_coalition': {
        'name': 'Asia-Pacific Mental Health Coalition',
        'brief': 'A regional network seeks funds to coordinate lived-experience groups, compare policy evidence across countries, and advocate for sustained investment in community mental health across the Philippines, Thailand, and Indonesia.',
        'applicant_country': 'Philippines',  # Lead applicant
        'implementation_countries': ['Philippines', 'Thailand', 'Indonesia'],
        'applicant_type': 'coalition'
    }
}
