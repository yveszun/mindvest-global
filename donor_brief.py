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
            'intervention_details': description_lower,
            'populations': ['youth', 'adolescent'],
            'topics': ['mental health', 'research', 'evaluation'],
            'need_type': 'research'
        })
    
    # Peer support patterns
    if any(term in description_lower for term in ['peer support', 'peer-to-peer', 'peer program']):
        needs.append({
            'intervention': 'peer support',
            'intervention_details': description_lower,
            'populations': ['youth', 'adolescent'],
            'topics': ['mental health'],
            'need_type': 'direct service'
        })
    
    # Advocacy patterns
    if any(term in description_lower for term in ['advocate', 'advocacy', 'campaign', 'policy']):
        # Determine specific advocacy type
        intervention_details = description_lower
        needs.append({
            'intervention': 'advocacy',
            'intervention_details': intervention_details,
            'populations': ['youth', 'adolescent'],
            'topics': ['mental health', 'policy', 'funding'],
            'need_type': 'advocacy'
        })
    
    # City/municipal budget patterns
    if any(term in description_lower for term in ['city', 'municipal', 'local government', 'budget']):
        if not any(n['intervention'] == 'advocacy' for n in needs):
            needs.append({
                'intervention': 'advocacy',
                'intervention_details': description_lower,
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
                'intervention_details': description_lower,
                'populations': ['youth', 'adolescent'],
                'topics': ['mental health'],
                'need_type': 'direct service'
            })
    
    # Default to general mental health support if no specific needs identified
    if not needs:
        needs.append({
            'intervention': 'mental health support',
            'intervention_details': description_lower,
            'populations': ['youth'],
            'topics': ['mental health'],
            'need_type': 'general'
        })
    
    return needs


def match_precedent_to_need(precedent: Dict, need: Dict, country: str) -> Tuple[bool, float, str, str]:
    """
    Determine if a precedent supports a specific need.
    
    General youth mental health programmes provide context but should only
    support specific interventions (like peer support) when the source
    establishes that connection.
    
    Returns:
        (matches, score, explanation, classification)
        
    Classification values:
        - 'direct_support': Directly supports this specific intervention
        - 'organizational_precedent': Unrestricted organizational funding that includes this work
        - 'related_context': Related work that provides context but not direct support
    """
    matches = False
    score = 0.0
    reasons = []
    classification = 'related_context'  # Default
    
    # Check intervention match
    need_intervention = need['intervention']
    
    # For peer support specifically, require explicit evidence
    if need_intervention == 'peer support':
        # Must explicitly support peer support
        if 'peer support' in precedent['supports']:
            matches = True
            score += 0.6
            reasons.append("explicitly supports peer support")
            # Check if unrestricted organizational or direct project
            if precedent.get('award_type') == 'unrestricted_organizational':
                classification = 'organizational_precedent'
            else:
                classification = 'direct_support'
        elif any('peer' in s for s in precedent['supports']):
            matches = True
            score += 0.5
            reasons.append("supports peer-based intervention")
            classification = 'direct_support'
        # General mental health programming can provide context but not direct support
        elif 'youth mental health' in precedent['supports'] or 'mental health support' in precedent['supports']:
            matches = True
            score += 0.2  # Lower score - context only
            reasons.append("general youth mental health (context, not specific to peer support)")
            classification = 'related_context'
    elif need_intervention == 'advocacy':
        # Check for specific advocacy type
        if 'advocacy' in precedent['supports'] or any('advocacy' in s for s in precedent['supports']):
            matches = True
            score += 0.5
            reasons.append(f"supports {need_intervention}")
            # Check if municipal/city budget specifically
            if any(word in need.get('intervention_details', '').lower() for word in ['municipal', 'city', 'budget', 'government funding']):
                # Only classify as direct support if precedent mentions municipal/city budget
                if any(word in ' '.join(precedent['supports']).lower() for word in ['municipal', 'city budget', 'government funding']):
                    classification = 'direct_support'
                else:
                    classification = 'related_context'
                    reasons.append("(youth advocacy, not municipal budget)")
            else:
                classification = 'direct_support'
        elif any(word in ' '.join(precedent['supports']) for word in ['policy', 'campaign']):
            matches = True
            score += 0.3
            reasons.append(f"related to {need_intervention}")
            classification = 'related_context'
    elif need_intervention in precedent['supports']:
        matches = True
        score += 0.5
        reasons.append(f"supports {need_intervention}")
        classification = 'direct_support'
    elif any(word in ' '.join(precedent['supports']) for word in need_intervention.split()):
        matches = True
        score += 0.3
        reasons.append(f"related to {need_intervention}")
        classification = 'related_context'
    
    # Check topic overlap
    topic_overlap = set(need['topics']) & set(precedent['topics'])
    if topic_overlap:
        score += 0.2
        reasons.append(f"addresses {', '.join(topic_overlap)}")
    
    # Check population match
    pop_overlap = set(need['populations']) & set(precedent['populations'])
    if pop_overlap:
        score += 0.15
        reasons.append(f"works with {', '.join(pop_overlap)}")
    
    # Geography considerations
    geo_match = False
    geo_note = None
    
    # Check if country matches
    if country in precedent['geography']:
        geo_match = True
        score += 0.2
        reasons.append(f"confirmed work in {country}")
    # Check if regional
    elif 'Global' in precedent['geography'] or 'Global South' in precedent['geography']:
        geo_match = True
        score += 0.08
        geo_note = f"Global programme (not {country}-specific)"
    else:
        # Different country - can inform but doesn't establish eligibility
        geo_note = f"Precedent from {precedent['geography'][0]}, not {country}"
        score += 0.03
    
    # Add note for unrestricted grants
    if precedent.get('award_type') == 'unrestricted_organizational':
        if not geo_note:
            geo_note = "Unrestricted organizational grant"
        else:
            geo_note += ". Unrestricted organizational grant"
    
    explanation = '; '.join(reasons)
    if geo_note:
        explanation = f"{explanation}. {geo_note}" if explanation else geo_note
    
    return (matches and score > 0.3, score, explanation, classification)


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
            is_match, score, explanation, classification = match_precedent_to_need(precedent, need, country)
            
            if is_match:
                matches.append({
                    'precedent': precedent,
                    'score': score,
                    'explanation': explanation,
                    'classification': classification,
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
    
    Requires evidence that the record matches the kind of work being proposed,
    such as evaluation of a youth mental health intervention, community delivery,
    or access to care. "Mental health" and "research" alone are insufficient.
    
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
        description_lower = description.lower()
        
        # Extract what intervention is being proposed
        intervention_keywords = {
            'peer support': ['peer support', 'peer-to-peer', 'peer program', 'peer-led'],
            'intervention evaluation': ['pilot', 'intervention', 'programme', 'program', 'delivery', 'implementation'],
            'community care': ['community', 'community-based', 'community health', 'primary care'],
            'access to care': ['access', 'service', 'care', 'treatment'],
            'youth mental health': ['youth', 'adolescent', 'young people', 'children', 'teen']
        }
        
        # Determine what kind of work is being proposed
        proposed_work = []
        for category, keywords in intervention_keywords.items():
            if any(kw in description_lower for kw in keywords):
                proposed_work.append(category)
        
        # If no clear intervention type, return empty
        if not proposed_work:
            return []
        
        # Search for relevant records
        with open(wellcome_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for row in reader:
                title = row.get('title', '').lower()
                desc = row.get('description', '').lower()
                combined = f"{title} {desc}"
                
                # Must have mental health focus
                mental_health_keywords = ['mental health', 'depression', 'anxiety', 'psychosocial', 'psychiatric']
                has_mh = any(kw in combined for kw in mental_health_keywords)
                
                if not has_mh:
                    continue
                
                # Must have research/evaluation focus
                research_keywords = ['evaluation', 'trial', 'effectiveness', 'efficacy', 'pilot', 'feasibility', 'implementation']
                has_research = any(kw in combined for kw in research_keywords)
                
                if not has_research:
                    continue
                
                # Must match at least one aspect of the proposed work
                # AND establish what intervention was evaluated
                relevance_score = 0
                matching_aspects = []
                is_direct_support = False  # Only true if record establishes evaluated intervention
                
                # For peer support evaluation: require explicit peer support intervention evidence
                if 'peer support' in proposed_work:
                    # Must have "peer support" or "peer-led" or similar, not just "peer-reviewed" or "peers"
                    peer_terms = ['peer support', 'peer-led', 'peer-based', 'peer counseling', 'peer counselling', 'peer mentoring']
                    has_peer_intervention = any(term in combined for term in peer_terms)
                    
                    if has_peer_intervention:
                        relevance_score += 0.6
                        matching_aspects.append('peer support intervention evaluation')
                        is_direct_support = True  # Establishes what was evaluated
                    # Otherwise, don't match - general youth mental health isn't enough
                
                # For general intervention evaluation: require clear intervention description
                if 'intervention evaluation' in proposed_work:
                    # Look for specific intervention types being evaluated
                    specific_interventions = [
                        'cognitive behavio', 'cbt', 'psychotherapy', 'counseling', 'counselling',
                        'peer support', 'peer-led', 'peer-based',
                        'group therapy', 'family therapy',
                        'psychosocial intervention', 'mental health intervention',
                        'prevention program', 'training program',
                        'community intervention', 'school-based intervention'
                    ]
                    
                    has_specific_intervention = any(term in combined for term in specific_interventions)
                    
                    if has_specific_intervention:
                        relevance_score += 0.4
                        matching_aspects.append('intervention evaluation (intervention type specified)')
                        is_direct_support = True  # Establishes what was evaluated
                    else:
                        # Has "intervention" but doesn't specify what - context only
                        if 'intervention' in combined or 'programme' in combined:
                            relevance_score += 0.2
                            matching_aspects.append('evaluation study (intervention type not specified)')
                            is_direct_support = False  # Doesn't establish what was evaluated
                
                # For community care: require community-based delivery evidence
                if 'community care' in proposed_work:
                    community_terms = ['community-based', 'community health worker', 'community delivery', 'primary care']
                    if any(term in combined for term in community_terms):
                        relevance_score += 0.3
                        matching_aspects.append('community-based care')
                        # Only direct support if intervention type also specified
                        if is_direct_support:
                            pass  # Keep existing classification
                        else:
                            is_direct_support = False  # Context only
                
                # Youth/adolescent population
                if 'youth mental health' in proposed_work:
                    youth_terms = ['youth', 'adolescent', 'young people', 'children', 'child', 'teen']
                    if any(term in combined for term in youth_terms):
                        relevance_score += 0.3
                        matching_aspects.append('youth/adolescent population')
                        # Population match alone doesn't make it direct support
                
                # Exclude specific conditions that don't match
                # Maternal/postnatal depression (unless also about youth)
                is_maternal_only = any(term in combined for term in ['maternal', 'postnatal', 'postpartum', 'mothers', 'infants']) and \
                                  not any(term in combined for term in ['youth', 'adolescent', 'young people', 'teen'])
                
                # Psychosis/schizophrenia (unless specifically requested)
                is_psychosis_only = any(term in combined for term in ['psychosis', 'schizophrenia', 'bipolar']) and \
                                   not any(term in proposed_work for term in ['psychosis', 'schizophrenia'])
                
                # Exclude HIV-only studies unless they're about mental health interventions
                exclude_hiv = 'hiv' in combined and not any(term in combined for term in ['mental health intervention', 'psychosocial support', 'depression', 'anxiety'])
                
                # Exclude basic science unless it's specifically about intervention
                exclude_terms = ['synaptic', 'synapse', 'neurobiological', 'neurobiology', 'cellular', 'molecular']
                is_basic_science = any(term in combined for term in exclude_terms)
                
                # Decide classification based on what the record establishes
                classification = 'related_context'  # Default
                if is_direct_support:
                    classification = 'direct_support'  # Record establishes what intervention was evaluated
                elif relevance_score >= 0.3 and matching_aspects:
                    classification = 'related_context'  # Provides context but doesn't establish intervention
                
                # Only include if relevance score is high enough and not excluded
                if relevance_score >= 0.3 and not is_basic_science and not exclude_hiv and not is_maternal_only and not is_psychosis_only and matching_aspects:
                    amount = float(row.get('amount_gbp', 0) or 0)
                    grant_id = row.get('grant_id', '')
                    
                    # Determine source URL - use specific grant URL if available, otherwise portfolio-level
                    source_url = row.get('source_url', '')
                    if not source_url or source_url == 'https://wellcome.org/grant-funding':
                        source_url_label = 'Portfolio-level link (specific grant page not available)'
                    else:
                        source_url_label = 'Grant record'
                    
                    precedent = {
                        'funder': 'Wellcome',
                        'programme': 'Research grants',
                        'grantee': row.get('recipient', 'Unknown'),
                        'year': int(row.get('award_date', '2020')[:4]) if row.get('award_date') else 2020,
                        'amount': amount if amount > 0 else None,
                        'currency': 'GBP',
                        'geography': ['Global'],
                        'populations': ['youth'] if 'youth/adolescent population' in matching_aspects else ['general'],
                        'topics': ['mental health', 'research', 'evaluation'],
                        'interventions': ['research', 'evaluation'],
                        'award_type': 'project',
                        'route_verified': False,
                        'what_established': f"Wellcome research: {row.get('title', 'Research project')[:120]}",
                        'source_url': source_url if source_url else 'https://wellcome.org/grant-funding',
                        'source_url_label': source_url_label,
                        'grant_id': grant_id,
                        'supports': matching_aspects
                    }
                    
                    matches.append({
                        'precedent': precedent,
                        'score': 0.5 + relevance_score,
                        'explanation': f"Wellcome evaluation study: {', '.join(matching_aspects)}",
                        'classification': classification,  # Set based on whether intervention is established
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
    lines.append("")
    
    for idx, result in enumerate(brief['needs'], 1):
        need = result['need']
        lines.append("-" * 70)
        lines.append(f"NEED {idx}: {need['intervention'].title()}")
        lines.append(f"Type: {need['need_type'].title()}")
        lines.append("")
        
        if result['has_precedent']:
            # Separate into recommendations and related funding using explicit classification
            recommendations = []
            related_funding = []
            
            for match in result['matches']:
                classification = match.get('classification', 'related_context')
                
                if classification in ['direct_support', 'organizational_precedent']:
                    recommendations.append(match)
                else:
                    related_funding.append(match)
            
            # Show recommendations
            if recommendations:
                lines.append(f"VERIFIED PRECEDENTS: {len(recommendations)}")
                lines.append("")
                
                for match_idx, match in enumerate(recommendations, 1):
                    prec = match['precedent']
                    lines.append(f"  Precedent {match_idx}:")
                    lines.append(f"  Funder: {prec['funder']}")
                    lines.append(f"  Programme: {prec['programme']}")
                    
                    # Special handling for Grassroot Soccer
                    if 'Grassroot Soccer' in prec['grantee']:
                        lines.append(f"  Grantee: {prec['grantee']}")
                        lines.append(f"  Award Type: Unrestricted 5-year funding to organization")
                        lines.append(f"  Organization's Work: Runs peer support programs including MindSKILLZ")
                        lines.append(f"  Note: Award does not fund MindSKILLZ specifically")
                    else:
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
                lines.append("VERIFIED PRECEDENTS: None found for this specific ask")
                lines.append("")
                
                # Special note for municipal budget
                if need['intervention'] == 'advocacy' and ('city' in brief['description'].lower() or 'municipal' in brief['description'].lower()):
                    lines.append("  Municipal budget advocacy: No verified precedent in the")
                    lines.append("  portfolios reviewed (Comic Relief, EMpower, ICONIQ, Wellcome).")
                    lines.append("")
            
            # Show related funding
            if related_funding:
                lines.append(f"RELATED FUNDING (context only, not direct support): {len(related_funding)}")
                lines.append("")
                
                for match_idx, match in enumerate(related_funding, 1):
                    prec = match['precedent']
                    lines.append(f"  Related {match_idx}: {prec['funder']} - {prec['grantee']} ({prec['year']})")
                    lines.append(f"    {match['explanation']}")
                    lines.append(f"    Source: {prec['source_url']}")
                    lines.append("")
        else:
            lines.append(f"  ⚠️  No verified precedent found for {need['intervention']}")
            if need['intervention'] == 'advocacy' and ('city' in brief['description'].lower() or 'municipal' in brief['description'].lower()):
                lines.append(f"  Municipal budget advocacy: No verified precedent in portfolios reviewed.")
            lines.append("")
    
    lines.append("=" * 70)
    lines.append("NOTES:")
    lines.append("- 'Unverified' route means no current open call confirmed")
    lines.append("- Precedents from other countries can inform asks without establishing")
    lines.append("  eligibility in your country")
    lines.append("- Contact funders directly to verify current funding opportunities")
    lines.append("- 'Related funding' provides context but does not directly support the ask")
    lines.append("=" * 70)
    
    return '\n'.join(lines)
