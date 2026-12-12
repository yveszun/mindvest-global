"""
Donor brief preparation module for MindVest Global.

Matches project descriptions to verified public precedents from Comic Relief,
EMpower, and ICONIQ's Youth Mental Wellbeing Co-Lab.
"""

from typing import List, Dict, Tuple


# Curated verified public records
# Each record distinguishes project-level awards from grantee relationships
VERIFIED_PRECEDENTS = [
    {
        'funder': 'Comic Relief',
        'programme': 'Bridging the Gaps: Strengthening mental health support for children and young people',
        'grantee': 'Programme (multiple grantees)',
        'year': 2019,
        'amount': 5_000_000,
        'currency': 'GBP',
        'geography': ['UK', 'Lower-middle income countries (5)'],
        'populations': ['children', 'young people', 'adolescent'],
        'topics': ['mental health'],
        'interventions': ['mental health support', 'services'],
        'award_type': 'programme',  # programme vs project-level award
        'route_verified': False,  # Whether route to funding is currently open
        'what_established': 'Comic Relief funded a £5 million programme for mental health support across UK and 5 lower-middle income countries',
        'source_url': 'https://www.comicrelief.com/news/bridging-the-gaps-our-journey-funding-mental-health-services-for-children-and-young-people-blog/',
        'supports': ['mental health support', 'youth mental health']
    },
    {
        'funder': 'Comic Relief',
        'programme': 'Juntanza Fund',
        'grantee': 'Afro-Colombian youth mental health advocates',
        'year': 2024,
        'amount': None,  # Amount not disclosed
        'currency': 'USD',
        'geography': ['Colombia'],
        'populations': ['youth', 'Afro-Colombian'],
        'topics': ['mental health', 'advocacy'],
        'interventions': ['advocacy', 'mental health advocacy'],
        'award_type': 'project',
        'route_verified': False,
        'what_established': 'Juntanza Fund made grant to empower Afro-Colombian youth as mental health advocates (youth advocacy, not specifically municipal budget advocacy)',
        'source_url': 'https://www.comicrelief.org/press/eight-next-gen-changemakers-named-to-comic-relief-us-youth-advisory-council',
        'supports': ['mental health advocacy', 'youth advocacy']
    },
    {
        'funder': 'ICONIQ Impact',
        'programme': 'Youth Mental Wellbeing Co-Lab',
        'grantee': 'Grassroot Soccer (one of 25 organizations)',
        'year': 2025,
        'amount': None,  # Exact amount not disclosed, described as "largest in org history"
        'currency': 'USD',
        'geography': ['Africa', 'Global South'],
        'populations': ['adolescent', 'youth', 'young people'],
        'topics': ['mental health', 'wellbeing', 'anxiety', 'depression'],
        'interventions': ['peer support', 'mental health programming', 'resilience'],
        'award_type': 'unrestricted_organizational',  # 5-year unrestricted grant, one of 25
        'route_verified': False,  # First cohort closed
        'what_established': 'ICONIQ Co-Lab awarded Grassroot Soccer unrestricted 5-year funding (one of 25 grantees in $112M collaborative fund) for peer support and resilience programming in Africa',
        'source_url': 'https://grassrootsoccer.org/articles/grassroot-soccer-receives-largest-grant-in-organizational-history-through-the-iconiq-impact-youth-mental-wellbeing-co-lab/',
        'context_url': 'https://www.enlightfoundation.org/post/enlight-foundation-is-proud-to-support-iconiq-impact-s-new-youth-mental-wellbeing-co-lab',
        'supports': ['peer support', 'youth mental health', 'resilience']
    },
    {
        'funder': 'EMpower',
        'programme': 'Core grantmaking',
        'grantee': 'South Africa mental health portfolio (20 organizations)',
        'year': 2016,
        'amount': None,
        'currency': 'USD',
        'geography': ['South Africa'],
        'populations': ['youth', 'young people', 'adolescent girls'],
        'topics': ['mental health', 'violence', 'safety'],
        'interventions': ['mental health support', 'safety', 'care'],
        'award_type': 'programme',
        'route_verified': False,
        'what_established': 'EMpower pivoted South Africa portfolio to focus on mental health, reaching 20 organizations by 2016',
        'source_url': 'https://sjn-static.s3.us-east-1.amazonaws.com/solutions-insights-lab-youth-mental-wellbeing/Interview+with+Deborah+Diedericks.pdf',
        'supports': ['youth mental health', 'mental health support in high-violence contexts']
    },
]


def extract_project_needs(description: str, country: str) -> List[Dict]:
    """
    Parse project description to extract distinct funding needs.
    
    Returns list of needs, each with intervention type and population.
    """
    description_lower = description.lower()
    needs = []
    
    # Research/evaluation patterns
    if any(term in description_lower for term in ['research', 'evaluation', 'evaluate', 'study', 'evidence']):
        needs.append({
            'intervention': 'research and evaluation',
            'populations': ['youth', 'adolescent'],
            'topics': ['mental health', 'research', 'evaluation'],
            'need_type': 'research'
        })
    
    # Peer support patterns
    if any(term in description_lower for term in ['peer support', 'peer-to-peer', 'peer program']):
        needs.append({
            'intervention': 'peer support',
            'populations': ['youth', 'adolescent'],
            'topics': ['mental health'],
            'need_type': 'direct service'
        })
    
    # Advocacy patterns
    if any(term in description_lower for term in ['advocate', 'advocacy', 'campaign', 'policy']):
        needs.append({
            'intervention': 'advocacy',
            'populations': ['youth', 'adolescent'],
            'topics': ['mental health', 'policy', 'funding'],
            'need_type': 'advocacy'
        })
    
    # City/municipal budget patterns
    if any(term in description_lower for term in ['city', 'municipal', 'local government', 'budget']):
        if not any(n['intervention'] == 'advocacy' for n in needs):
            needs.append({
                'intervention': 'advocacy',
                'populations': ['youth', 'adolescent'],
                'topics': ['policy', 'budget', 'funding'],
                'need_type': 'advocacy'
            })
    
    # Pilot/programme patterns
    if any(term in description_lower for term in ['pilot', 'programme', 'program', 'service']):
        # Only add if not already covered
        if not any(n['intervention'] in ['peer support', 'mental health programming', 'research and evaluation'] for n in needs):
            needs.append({
                'intervention': 'mental health programming',
                'populations': ['youth', 'adolescent'],
                'topics': ['mental health'],
                'need_type': 'direct service'
            })
    
    # Default to general mental health support if no specific needs identified
    if not needs:
        needs.append({
            'intervention': 'mental health support',
            'populations': ['youth'],
            'topics': ['mental health'],
            'need_type': 'general'
        })
    
    return needs


def match_precedent_to_need(precedent: Dict, need: Dict, country: str) -> Tuple[bool, float, str]:
    """
    Determine if a precedent supports a specific need.
    
    Returns:
        (matches, score, explanation)
    """
    matches = False
    score = 0.0
    reasons = []
    
    # Check intervention match
    need_intervention = need['intervention']
    if need_intervention in precedent['supports']:
        matches = True
        score += 0.5
        reasons.append(f"supports {need_intervention}")
    
    # Check if any intervention keywords match
    for support in precedent['supports']:
        if any(word in support for word in need_intervention.split()):
            matches = True
            score += 0.3
            break
    
    # Check topic overlap
    topic_overlap = set(need['topics']) & set(precedent['topics'])
    if topic_overlap:
        score += 0.3
        reasons.append(f"addresses {', '.join(topic_overlap)}")
    
    # Check population match
    pop_overlap = set(need['populations']) & set(precedent['populations'])
    if pop_overlap:
        score += 0.2
        reasons.append(f"works with {', '.join(pop_overlap)}")
    
    # Geography considerations
    geo_match = False
    geo_note = None
    
    # Check if country matches
    if country in precedent['geography']:
        geo_match = True
        score += 0.3
        reasons.append(f"confirmed work in {country}")
    # Check if regional
    elif 'Global' in precedent['geography'] or 'Global South' in precedent['geography']:
        geo_match = True
        score += 0.1
        geo_note = f"Global programme (not {country}-specific)"
    else:
        # Different country - can inform but doesn't establish eligibility
        geo_note = f"Precedent from {precedent['geography'][0]}, not {country}"
        score += 0.05
    
    explanation = '; '.join(reasons)
    if geo_note:
        explanation = f"{explanation}. {geo_note}" if explanation else geo_note
    
    return (matches and score > 0.3, score, explanation)


def generate_donor_brief(description: str, country: str, include_wellcome: bool = True) -> Dict:
    """
    Generate donor brief with matched precedents.
    
    Args:
        description: Project description
        country: Project country
        include_wellcome: Whether to include Wellcome records for research/evaluation
        
    Returns:
        Dictionary with needs and matched precedents
    """
    # Extract distinct needs from description
    needs = extract_project_needs(description, country)
    
    results = []
    
    for need in needs:
        # Find matching precedents
        matches = []
        
        for precedent in VERIFIED_PRECEDENTS:
            is_match, score, explanation = match_precedent_to_need(precedent, need, country)
            
            if is_match:
                matches.append({
                    'precedent': precedent,
                    'score': score,
                    'explanation': explanation,
                    'need': need
                })
        
        # For research/evaluation needs, try to find Wellcome records
        if include_wellcome and need['intervention'] == 'research and evaluation':
            wellcome_matches = search_wellcome_records(description, country, limit=3)
            matches.extend(wellcome_matches)
        
        # Sort by score and take top 3
        matches.sort(key=lambda x: x['score'], reverse=True)
        top_matches = matches[:3]
        
        if top_matches:
            results.append({
                'need': need,
                'matches': top_matches,
                'has_precedent': True
            })
        else:
            results.append({
                'need': need,
                'matches': [],
                'has_precedent': False
            })
    
    return {
        'description': description,
        'country': country,
        'needs': results,
        'total_needs': len(needs),
        'needs_with_precedent': sum(1 for r in results if r['has_precedent'])
    }


def search_wellcome_records(description: str, country: str, limit: int = 3) -> List[Dict]:
    """
    Search Wellcome award records for research/evaluation precedents.
    
    Args:
        description: Project description
        country: Project country
        limit: Maximum number of records to return
        
    Returns:
        List of matches in same format as other precedents
    """
    try:
        from pathlib import Path
        import csv
        
        data_root = Path(__file__).parent / 'data'
        wellcome_file = data_root / 'wellcome_full_analytical.csv'
        
        if not wellcome_file.exists():
            return []
        
        matches = []
        
        # Search for mental health research records
        with open(wellcome_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for row in reader:
                title = row.get('title', '').lower()
                desc = row.get('description', '').lower()
                
                # Look for mental health research keywords
                mental_health_keywords = ['mental health', 'depression', 'anxiety', 'psychosocial', 'wellbeing', 'well-being']
                research_keywords = ['research', 'study', 'trial', 'evaluation', 'evidence']
                
                has_mh = any(kw in title or kw in desc for kw in mental_health_keywords)
                has_research = any(kw in title or kw in desc for kw in research_keywords)
                
                if has_mh and has_research:
                    # Create precedent format
                    amount = float(row.get('amount_gbp', 0) or 0)
                    
                    precedent = {
                        'funder': 'Wellcome',
                        'programme': 'Research grants',
                        'grantee': row.get('recipient', 'Unknown'),
                        'year': int(row.get('award_date', '2020')[:4]) if row.get('award_date') else 2020,
                        'amount': amount if amount > 0 else None,
                        'currency': 'GBP',
                        'geography': ['Global'],
                        'populations': ['general'],
                        'topics': ['mental health', 'research'],
                        'interventions': ['research'],
                        'award_type': 'project',
                        'route_verified': False,
                        'what_established': f"Wellcome awarded research grant: {row.get('title', 'Research project')[:100]}",
                        'source_url': row.get('source_url', 'https://wellcome.org/grant-funding'),
                        'supports': ['mental health research', 'evaluation']
                    }
                    
                    # Score based on relevance
                    score = 0.5  # Base score for research match
                    
                    # Additional points for youth/adolescent keywords
                    youth_keywords = ['youth', 'adolescent', 'young people', 'children']
                    if any(kw in title or kw in desc for kw in youth_keywords):
                        score += 0.2
                    
                    matches.append({
                        'precedent': precedent,
                        'score': score,
                        'explanation': f"Wellcome mental health research grant ({precedent['year']})",
                        'need': {'intervention': 'research and evaluation'}
                    })
                    
                    if len(matches) >= limit:
                        break
        
        return matches
        
    except Exception as e:
        # If Wellcome search fails, return empty list
        return []


def format_brief_as_text(brief: Dict) -> str:
    """Format donor brief as plain text for easy copying."""
    lines = []
    lines.append("=" * 70)
    lines.append("DONOR BRIEF")
    lines.append("=" * 70)
    lines.append(f"Project: {brief['description']}")
    lines.append(f"Country: {brief['country']}")
    lines.append("")
    lines.append(f"Funding Needs Identified: {brief['total_needs']}")
    lines.append(f"Needs with Verified Precedent: {brief['needs_with_precedent']}")
    lines.append("")
    
    for idx, result in enumerate(brief['needs'], 1):
        need = result['need']
        lines.append("-" * 70)
        lines.append(f"NEED {idx}: {need['intervention'].title()}")
        lines.append(f"Type: {need['need_type'].title()}")
        lines.append("")
        
        if result['has_precedent']:
            for match_idx, match in enumerate(result['matches'], 1):
                prec = match['precedent']
                lines.append(f"  Precedent {match_idx}:")
                lines.append(f"  Funder: {prec['funder']}")
                lines.append(f"  Programme: {prec['programme']}")
                lines.append(f"  Grantee: {prec['grantee']}")
                lines.append(f"  Year: {prec['year']}")
                
                if prec['amount']:
                    amount_str = f"{prec['currency']} {prec['amount']:,}"
                else:
                    amount_str = "Amount not publicly disclosed"
                lines.append(f"  Amount: {amount_str}")
                
                lines.append(f"  What This Establishes: {prec['what_established']}")
                lines.append(f"  What It Supports: {match['explanation']}")
                
                route_status = "Open" if prec['route_verified'] else "Unverified"
                lines.append(f"  Route to Funding: {route_status}")
                
                lines.append(f"  Source: {prec['source_url']}")
                lines.append("")
        else:
            lines.append(f"  ⚠️  No verified precedent found for {need['intervention']}")
            lines.append(f"  This funding need requires further research.")
            lines.append("")
    
    lines.append("=" * 70)
    lines.append("NOTES:")
    lines.append("- 'Unverified' route means no current open call confirmed")
    lines.append("- Precedents from other countries can inform asks without establishing")
    lines.append("  eligibility in your country")
    lines.append("- Contact funders directly to verify current funding opportunities")
    lines.append("=" * 70)
    
    return '\n'.join(lines)
