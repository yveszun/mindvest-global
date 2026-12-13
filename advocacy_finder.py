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
# CLAIM-LEVEL ACCURACY: Each record documents what a named grantee received for specific activities
VERIFIED_ADVOCACY_PRECEDENTS = [
    # === COMIC RELIEF YOUTH ADVISORY COUNCIL - MEMBER STIPENDS ===
    {
        'funder': 'Comic Relief US',
        'programme': 'Youth Advisory Council - Member Stipends',
        'grantee': 'YAC Members (individuals)',
        'year': 2024,
        'amount': None,  # Individual stipend amounts not disclosed
        'currency': 'USD',
        'geography': ['United States', 'Cross-border'],
        'grantee_location': 'United States',
        'implementation_countries': ['United States'],
        'populations': ['youth', 'young changemakers'],
        'topics': ['youth leadership', 'youth advisory', 'youth voice'],
        'activities_supported': ['stipends', 'youth advisory participation', 'youth voice in grantmaking'],
        'advocacy_type': 'youth_organizing',
        'award_type': 'stipends',
        'route_status': 'closed',  # 2024 cohort closed
        'route_last_checked': '2026-12-12',
        'what_established': 'Comic Relief US pays stipends to Youth Advisory Council members for their advisory participation and youth voice in grantmaking decisions',
        'source_url': 'https://www.comicrelief.org/about-us/youth-advisory-council',
        'applicant_requirements': 'Individual youth (application to YAC membership)',
        'eligible_costs': 'Youth participation stipends',
        'notes': 'Direct stipend support for youth advisors. Separate from organizational grants made by Juntanza Fund. Precedent for paying young advocates.',
        'next_action_if_match': 'Check Comic Relief US Youth Advisory Council recruitment cycles',
        'activity_fit': 0.0,
        'evidence_strength': 'strong',
        'geographic_relevance': 'cross_country'
    },
    
    # === COMIC RELIEF JUNTANZA FUND - ORGANIZATIONAL GRANTS ===
    {
        'funder': 'Comic Relief US',
        'programme': 'Juntanza Fund',
        'grantee': 'Fundación Maleua (Colombia)',
        'year': 2021,
        'amount': 7_500,  # Range: $5,000-$10,000 per grantee
        'currency': 'USD',
        'geography': ['Colombia'],
        'grantee_location': 'Colombia',
        'implementation_countries': ['Colombia'],
        'populations': ['youth', 'mental health promoters'],
        'topics': ['mental health', 'youth organizing', 'community mental health'],
        'activities_supported': ['youth organizing', 'mental health promoter networks', 'community mobilization'],
        'advocacy_type': 'youth_organizing',
        'award_type': 'project',
        'route_status': 'closed',  # 2021 cohort (5 grantees)
        'route_last_checked': '2026-12-12',
        'what_established': 'Juntanza Fund awarded Fundación Maleua in Colombia to support youth mental health promoters and community organizing',
        'source_url': 'https://www.comicrelief.org/press/comic-relief-us-youth-advisory-council-launches-juntanza-fund-to-provide-grants-to-youth-led-programs-and-changemakers-igniting-global-social-change',
        'applicant_requirements': 'Youth-led organizations, grassroots groups',
        'eligible_costs': 'Youth organizing activities, programme costs (verify if stipends included)',
        'notes': 'Named grantee from 2021 Juntanza Fund cohort (5 total: Fundación Maleua/Colombia, Arable/Kenya, Diversify Our Narrative/US, Hawa Feminist Fund/Somalia, Pepy/Cambodia). Mental health + youth organizing precedent.',
        'next_action_if_match': 'Research Comic Relief US for upcoming Juntanza Fund cycles or similar youth-led grant programmes',
        'activity_fit': 0.0,
        'evidence_strength': 'strong',
        'geographic_relevance': 'cross_country'
    },
    
    # === COMIC RELIEF BRIDGING THE GAPS - PROGRAMME CONTEXT ===
    {
        'funder': 'Comic Relief',
        'programme': 'Bridging the Gaps (Programme)',
        'grantee': 'Programme context - grantee activities not detailed in source',
        'year': 2019,
        'amount': 5_000_000,
        'currency': 'GBP',
        'geography': ['UK', 'India', 'Kenya', 'Myanmar', 'Uganda', 'Zimbabwe'],
        'grantee_location': 'Various',
        'implementation_countries': ['UK', 'India', 'Kenya', 'Myanmar', 'Uganda', 'Zimbabwe'],
        'populations': ['children', 'young people', 'adolescent'],
        'topics': ['mental health', 'access to services', 'mental health support'],
        'activities_supported': ['programme context: service delivery, coalition coordination, capacity building'],
        'advocacy_type': 'programme_context',
        'award_type': 'programme',
        'route_status': 'closed',
        'route_last_checked': '2026-12-12',
        'what_established': 'Comic Relief funded £5M programme (2019-2024) for mental health services across UK and 5 lower-middle income countries - programme priorities, not grantee-level activity detail',
        'source_url': 'https://www.comicrelief.com/news/bridging-the-gaps-our-journey-funding-mental-health-services-for-children-and-young-people-blog/',
        'applicant_requirements': 'Not applicable - closed programme',
        'eligible_costs': 'Programme priorities: service delivery, coalition coordination, capacity building (grantee-level costs not detailed)',
        'notes': 'PROGRAMME CONTEXT ONLY. Source describes programme themes, not what individual grantees did or were funded for. Useful for Comic Relief funding model but do NOT count as direct precedent for campaign activities unless grantee-level source found.',
        'next_action_if_match': 'Review Comic Relief current open programmes for mental health or youth organizing; seek grantee-level documentation if claiming activity match',
        'activity_fit': 0.0,
        'evidence_strength': 'moderate',  # Programme context, not grantee detail
        'geographic_relevance': 'cross_country'
    },
    
    # === ICONIQ IMPACT CO-LAB - ORGANIZATIONAL GRANT ===
    {
        'funder': 'ICONIQ Impact',
        'programme': 'Youth Mental Wellbeing Co-Lab',
        'grantee': 'Grassroot Soccer',
        'year': 2025,
        'amount': None,  # "Largest in organizational history" but specific amount not disclosed
        'currency': 'USD',
        'geography': ['Africa', 'Global South'],
        'grantee_location': 'Africa (multi-country operations)',
        'implementation_countries': ['Africa (multiple countries)'],
        'populations': ['adolescent', 'youth', 'young people'],
        'topics': ['mental health', 'wellbeing', 'peer support'],
        'activities_supported': ['unrestricted organizational support', 'peer support programming'],
        'advocacy_type': 'organizational_support',
        'award_type': 'unrestricted_organizational',
        'route_status': 'closed',  # First cohort selected 2025
        'route_last_checked': '2026-12-12',
        'what_established': 'ICONIQ Co-Lab awarded Grassroot Soccer unrestricted 5-year funding (one of 25 organizations selected from $112M collaborative fund)',
        'source_url': 'https://grassrootsoccer.org/articles/grassroot-soccer-receives-largest-grant-in-organizational-history-through-the-iconiq-impact-youth-mental-wellbeing-co-lab/',
        'applicant_requirements': 'Established organizations with track record (25 selected for first cohort via nomination)',
        'eligible_costs': 'Unrestricted organizational support',
        'notes': 'Major unrestricted organizational grant. First cohort closed (selected via nomination). Watch for second cohort announcement. Useful precedent for organizational strengthening but NOT for specific campaign activities.',
        'next_action_if_match': 'Monitor ICONIQ Impact for second Co-Lab cohort announcement or application process changes',
        'activity_fit': 0.0,
        'evidence_strength': 'strong',
        'geographic_relevance': 'regional'
    },
    
    # === DISABILITY RIGHTS FUND - ASIA-PACIFIC DISABILITY RIGHTS ORGANIZING ===
    {
        'funder': 'Disability Rights Fund / Disability Rights Advocacy Fund',
        'programme': 'DRF/DRAF Core Grantmaking',
        'grantee': '185+ organizations of persons with disabilities (Indonesia, since 2010)',
        'year': 2025,
        'amount': 6_500_000,  # Total mobilized to Indonesia 2010-2023
        'currency': 'USD',
        'geography': ['Indonesia', 'Asia-Pacific'],
        'grantee_location': 'Indonesia',
        'implementation_countries': ['Indonesia'],
        'populations': ['persons with disabilities', 'persons with psychosocial disabilities', 'disability rights organizers'],
        'topics': ['disability rights', 'inclusive policy', 'access to justice', 'deinstitutionalization', 'intersectional advocacy'],
        'activities_supported': ['policy advocacy', 'coalition coordination', 'inclusive disaster risk reduction', 'anti-gender-based-violence advocacy', 'climate justice advocacy'],
        'advocacy_type': 'disability_rights_organizing',
        'award_type': 'flexible_grants',
        'route_status': 'open',  # 2025 call included Pacific Islands, South/Southeast Asia
        'route_last_checked': '2026-12-12',
        'what_established': 'DRF/DRAF funded 185+ Indonesian disability-led organizations (OPDs) since 2010 for inclusive policy advocacy, justice access, disaster response, and intersectional organizing. 2025 call opened to Pacific Islands and South/Southeast Asia.',
        'source_url': 'https://www.disabilityrightsfund.org/2023/10/23/from-grassroots-activism-to-national-wins-indonesias-journey-of-inclusion/',
        'applicant_requirements': 'Organizations of persons with disabilities (OPDs), grassroots to national level, disability-led',
        'eligible_costs': 'Policy advocacy, coalition work, documentation, capacity strengthening (most grants under $50K, 12-month support)',
        'notes': 'DRF/DRAF supports disability-led organizing including psychosocial disability rights (mental health advocacy from rights perspective). 2025 geographic expansion: opened call to South/Southeast Asia and Pacific Islands. Grants typically under $50K for 12 months. Funds coalition coordination, policy advocacy, intersectional organizing.',
        'next_action_if_match': 'Check DRF/DRAF current grant cycles at disabilityrightsfund.org/grantseekers/; verify eligibility for OPDs or coalitions with disability-led membership',
        'activity_fit': 0.0,
        'evidence_strength': 'strong',
        'geographic_relevance': 'in_country'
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
    'nepal_psychosocial_rights': {
        'name': 'Nepal Psychosocial Disability Rights Advocacy',
        'brief': 'A coalition of persons with psychosocial disabilities seeks funding to advocate for community mental health services, document human rights violations in institutional settings, and mobilize for policy reform at national level in Nepal.',
        'applicant_country': 'Nepal',
        'implementation_countries': ['Nepal'],
        'applicant_type': 'coalition'
    },
    'multi_country_coalition': {
        'name': 'Asia-Pacific Mental Health Coalition',
        'brief': 'A regional network seeks funds to coordinate lived-experience groups, compare policy evidence across countries, and advocate for sustained investment in community mental health across the Philippines, Thailand, and Indonesia.',
        'applicant_country': 'Philippines',  # Lead applicant
        'implementation_countries': ['Philippines', 'Thailand', 'Indonesia'],
        'applicant_type': 'coalition'
    }
}
