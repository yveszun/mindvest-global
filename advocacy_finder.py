"""
Advocacy Funder Finder for MindVest Global.

Matches advocacy campaigns to verified funding precedents across Asia-Pacific.

REAL DATA BUILD:
This build uses named, documented funding relationships and current application routes.
All precedents verified from official sources (funder announcements, directories, reports).
Test cases use actual funded projects as retrospective matching exercises.
"""

from typing import List, Dict, Tuple
from datetime import datetime


# Verified advocacy funding precedents - REAL RECORDS
# Each record documents:
# - What a named grantee received (or funding relationship if amount unpublished)
# - For what activities (or blank if project-level source not available)
# - From which funder programme
# - With source URL for verification
#
# EVIDENCE TYPES:
# - 'award': Specific grant with amount, year, activities documented
# - 'grantee_listing': Named in grantee list, funding relationship confirmed, details unpublished
# - 'programme_context': Programme description without grantee-level detail
#
# ROUTE STATUS (checked 2026-12-12):
# - 'open': Active call accepting applications with deadline
# - 'closed': Past cohort/no current cycle
# - 'rolling': Accepts applications year-round
#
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
        'evidence_type': 'award',
        'route_status': 'closed',  # 2024 cohort closed
        'call_status': '2024 cohort closed; check for future YAC recruitment',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'Comic Relief US pays stipends to Youth Advisory Council members for their advisory participation and youth voice in grantmaking decisions',
        'source_url': 'https://www.comicrelief.org/about-us/youth-advisory-council',
        'applicant_requirements': 'Individual youth (application to YAC membership)',
        'eligible_costs': 'Youth participation stipends',
        'applicant_fit_check': 'Individual youth application, not organizational',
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
        'evidence_type': 'award',
        'route_status': 'closed',  # 2021 cohort (5 grantees)
        'call_status': '2021 cohort closed; monitor for future Juntanza cycles',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'Juntanza Fund awarded Fundación Maleua in Colombia to support youth mental health promoters and community organizing',
        'source_url': 'https://www.comicrelief.org/press/comic-relief-us-youth-advisory-council-launches-juntanza-fund-to-provide-grants-to-youth-led-programs-and-changemakers-igniting-global-social-change',
        'applicant_requirements': 'Youth-led organizations, grassroots groups',
        'eligible_costs': 'Youth organizing activities, programme costs (verify if stipends included)',
        'applicant_fit_check': 'Youth-led organization required',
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
        'evidence_type': 'programme_context',
        'route_status': 'closed',
        'call_status': 'Programme ended 2024',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'Comic Relief funded £5M programme (2019-2024) for mental health services across UK and 5 lower-middle income countries - programme priorities, not grantee-level activity detail',
        'source_url': 'https://www.comicrelief.com/news/bridging-the-gaps-our-journey-funding-mental-health-services-for-children-and-young-people-blog/',
        'applicant_requirements': 'Not applicable - closed programme',
        'eligible_costs': 'Programme priorities: service delivery, coalition coordination, capacity building (grantee-level costs not detailed)',
        'applicant_fit_check': 'Programme context only - cannot assess applicant fit',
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
        'evidence_type': 'award',
        'route_status': 'closed',  # First cohort selected 2025
        'call_status': 'First cohort closed; second cohort not announced',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'ICONIQ Co-Lab awarded Grassroot Soccer unrestricted 5-year funding (one of 25 organizations selected from $112M collaborative fund)',
        'source_url': 'https://grassrootsoccer.org/articles/grassroot-soccer-receives-largest-grant-in-organizational-history-through-the-iconiq-impact-youth-mental-wellbeing-co-lab/',
        'applicant_requirements': 'Established organizations with track record (25 selected for first cohort via nomination)',
        'eligible_costs': 'Unrestricted organizational support',
        'applicant_fit_check': 'First cohort was nomination-based; established organizations with track record',
        'notes': 'Major unrestricted organizational grant. First cohort closed (selected via nomination). Watch for second cohort announcement. Useful precedent for organizational strengthening but NOT for specific campaign activities.',
        'next_action_if_match': 'Monitor ICONIQ Impact for second Co-Lab cohort announcement or application process changes',
        'activity_fit': 0.0,
        'evidence_strength': 'strong',
        'geographic_relevance': 'regional'
    },
    
    # === DISABILITY RIGHTS ADVOCACY FUND - INDONESIA ===
    # Known record for retrospective test case
    {
        'funder': 'Disability Rights Advocacy Fund (DRAF)',
        'programme': 'DRAF Core Grantmaking',
        'grantee': 'Yayasan Indonesian Mental Health Association (Indonesia)',
        'year': 2022,
        'amount': 61_000,
        'currency': 'USD',
        'geography': ['Indonesia'],
        'grantee_location': 'Indonesia',
        'implementation_countries': ['Indonesia'],
        'populations': ['persons with psychosocial disabilities'],
        'topics': ['legal capacity', 'deinstitutionalization', 'disability rights', 'guardianship reform'],
        'activities_supported': ['advocacy to end guardianship', 'deinstitutionalization advocacy', 'legal capacity reform'],
        'advocacy_type': 'disability_rights_organizing',
        'award_type': 'project',
        'evidence_type': 'award',
        'route_status': 'closed',  # Historical award, 2026 DRF/DRAF round closed
        'call_status': 'DRF/DRAF 2026 round closed; check back 2027',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'DRAF awarded Yayasan Indonesian Mental Health Association $61,000 (2022) for advocacy to end guardianship and institutionalization of persons with psychosocial disabilities',
        'source_url': 'https://www.disabilityrightsfund.org/grants-directory/',
        'applicant_requirements': 'Organizations of persons with disabilities (OPDs), disability-led',
        'eligible_costs': 'Advocacy, legal reform campaigns, coalition coordination',
        'applicant_fit_check': 'OPD status required; IMHA precedent shows psychosocial disability organizations eligible',
        'notes': 'RETROSPECTIVE TEST CASE. This award is used to test whether matcher can recover known funder. Indonesian Mental Health Association (IMHA/Yayasan) worked on ending guardianship laws and promoting supported decision-making for persons with psychosocial disabilities.',
        'next_action_if_match': 'Subscribe to DRF/DRAF newsletter for 2027 grant round at disabilityrightsfund.org/grantseekers/',
        'activity_fit': 0.0,
        'evidence_strength': 'strong',
        'geographic_relevance': 'in_country'
    },
    
    {
        'funder': 'Disability Rights Fund',
        'programme': 'DRF Core Grantmaking',
        'grantee': 'PUSPADI Bali (Indonesia)',
        'year': 2025,
        'amount': 25_000,
        'currency': 'USD',
        'geography': ['Indonesia', 'Bali'],
        'grantee_location': 'Bali, Indonesia',
        'implementation_countries': ['Indonesia'],
        'populations': ['persons with disabilities'],
        'topics': ['disability rights', 'disability data', 'coordinated advocacy'],
        'activities_supported': ['disability data collection', 'data analysis', 'coordinated advocacy'],
        'advocacy_type': 'disability_rights_organizing',
        'award_type': 'project',
        'evidence_type': 'award',
        'route_status': 'closed',  # 2026 grant round closed per grantseekers page
        'call_status': '2026 round closed; check back 2027',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'DRF awarded PUSPADI Bali $25,000 (2025) for disability data collection and analysis to support coordinated advocacy',
        'source_url': 'https://www.disabilityrightsfund.org/grants-directory/',
        'applicant_requirements': 'Organizations of persons with disabilities (OPDs), disability-led, must be in eligible geography',
        'eligible_costs': 'Advocacy, documentation, coalition coordination, capacity building (grants typically under $50K)',
        'applicant_fit_check': 'OPD status required; majority staff/board/volunteers must be persons with disabilities or family members',
        'notes': 'Named award from DRF grants directory. PUSPADI Bali received funding for disability data work supporting coordinated advocacy. 2026 grant round CLOSED per official grantseekers page - decisions made Dec 2026, projects start Jan 2027. Check disabilityrightsfund.org in 2027 for next round.',
        'next_action_if_match': 'Subscribe to DRF newsletter for 2027 grant round announcement at disabilityrightsfund.org/grantseekers/',
        'activity_fit': 0.0,
        'evidence_strength': 'strong',
        'geographic_relevance': 'in_country'
    },
    
    {
        'funder': 'Disability Rights Fund',
        'programme': 'DRF National Coalition Grants',
        'grantee': 'KOSHISH (Nepal)',
        'year': 2021,
        'amount': None,  # Amount not disclosed in annual report
        'currency': 'USD',
        'geography': ['Nepal', 'South Asia'],
        'grantee_location': 'Nepal',
        'implementation_countries': ['Nepal'],
        'populations': ['persons with psychosocial disabilities', 'mental health advocates'],
        'topics': ['psychosocial disability rights', 'mental health', 'disability rights'],
        'activities_supported': ['national coalition work'],  # Only coalition relationship established from source
        'advocacy_type': 'disability_rights_organizing',
        'award_type': 'coalition_grant',
        'evidence_type': 'grantee_listing',
        'route_status': 'closed',  # 2026 grant round closed per grantseekers page
        'call_status': '2026 round closed; check back 2027',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'DRF funded KOSHISH as National Coalition grantee (2021 annual report). KOSHISH is Nepal-based psychosocial disability organization founded 2008.',
        'source_url': 'https://www.disabilityrightsfund.org/wp-content/uploads/2024/07/DRF-DRAF-AR2022-032922.pdf',
        'applicant_requirements': 'Organizations of persons with disabilities (OPDs), national coalitions',
        'eligible_costs': 'Coalition coordination, advocacy (verify specific eligible costs in next call)',
        'applicant_fit_check': 'OPD status required; KOSHISH precedent shows psychosocial disability organizations are eligible',
        'notes': 'Named as National Coalition grantee in 2021 annual report (page 13). KOSHISH founded 2008, led by persons with lived experience of mental health issues, works on psychosocial disability rights. Specific project activities not detailed in source - only coalition funding relationship established. 2026 grant round CLOSED.',
        'next_action_if_match': 'Subscribe to DRF newsletter for 2027 round; note KOSHISH precedent shows psychosocial disability orgs eligible',
        'activity_fit': 0.0,
        'evidence_strength': 'moderate',  # Funding relationship confirmed, specific activities not detailed
        'geographic_relevance': 'in_country'
    },
    
    {
        'funder': 'Disability Rights Fund',
        'programme': 'DRF Core Grantmaking',
        'grantee': 'Fiji Disabled Peoples Federation (Fiji)',
        'year': 2020,
        'amount': None,  # Amount not disclosed
        'currency': 'USD',
        'geography': ['Fiji', 'Pacific Islands'],
        'grantee_location': 'Fiji',
        'implementation_countries': ['Fiji'],
        'populations': ['persons with disabilities'],
        'topics': ['disability rights', 'COVID-19 impact', 'pandemic response'],
        'activities_supported': ['survey/documentation', 'COVID-19 impact assessment'],
        'advocacy_type': 'disability_rights_organizing',
        'award_type': 'project',
        'evidence_type': 'award',
        'route_status': 'closed',  # 2026 grant round closed per grantseekers page
        'call_status': '2026 round closed; check back 2027',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'DRF funded Fiji Disabled Peoples Federation in 2020 to survey persons with disabilities about COVID-19 pandemic impacts',
        'source_url': 'https://www.disabilityrightsfund.org/wp-content/uploads/ETR-English-FijiCovid19-V2-29.11.23-1.pdf',
        'applicant_requirements': 'Organizations of persons with disabilities (OPDs)',
        'eligible_costs': 'Documentation, advocacy, survey work',
        'applicant_fit_check': 'OPD status required; Pacific Islands organizations eligible',
        'notes': 'DRF funded Fiji DPF (2020) for COVID-19 impact survey among persons with disabilities. Pacific Islands precedent. 2026 grant round CLOSED - DRF expanded to Pacific Islands in 2025 call, but that round is now closed. Next call expected 2027.',
        'next_action_if_match': 'Subscribe to DRF newsletter for 2027 round; note Pacific Islands now in eligible geography',
        'activity_fit': 0.0,
        'evidence_strength': 'strong',
        'geographic_relevance': 'regional'
    },
    
    # === SOUTHEAST ASIA GBV PREVENTION PLATFORM - DEMONSTRATE & ADVOCATE GRANTS ===
    # Round 1 grantees (end 2025), source: official LinkedIn announcement
    
    {
        'funder': 'Southeast Asia GBV Prevention Platform',
        'programme': 'Demonstrate & Advocate Grants - Round 1',
        'grantee': 'FundLife International Inc. (Philippines)',
        'year': 2025,
        'amount': None,  # Amount range published but specific award not disclosed
        'currency': 'AUD',
        'geography': ['Philippines', 'Southeast Asia'],
        'grantee_location': 'Philippines',
        'implementation_countries': ['Philippines'],  # Eastern Visayas region
        'populations': ['adolescent girls', 'young people', 'girls'],
        'topics': ['technology-facilitated gender-based violence', 'GBV prevention', 'primary prevention', 'harmful gender norms'],
        'activities_supported': ['coalition coordination', 'primary prevention', 'baseline convening', 'advocacy'],
        'advocacy_type': 'coalition_organizing',
        'award_type': 'project',
        'evidence_type': 'award',
        'route_status': 'closed',  # Round 1 closed, Round 2 open separately
        'call_status': 'Round 1 closed; Round 2 open Nov 25 2026 - Jan 6 2027',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'Southeast Asia GBV Prevention Platform funded FundLife International for Girls Got This Circle - Eastern Visayas Coalition, working on primary prevention of technology-facilitated GBV',
        'source_url': 'https://www.linkedin.com/posts/southeast-asia-gbv-prevention-platform_gbvprevention-genderbasedviolence-southeastasia-activity-7483747330924613632-cmfm',
        'project_url': 'https://www.fundlife.org/post/fundlife-brings-together-17-organisations-to-strengthen-primary-prevention-of-technology-facilitated',
        'applicant_requirements': 'Civil society organizations in Southeast Asia working on GBV prevention',
        'eligible_costs': 'Coalition work, evidence generation, advocacy campaigns (verify Round 2 specifics)',
        'applicant_fit_check': 'Southeast Asia geography; GBV prevention focus required; CSOs and networks eligible',
        'notes': 'RETROSPECTIVE TEST CASE. FundLife\'s actual project: Girls Got This Circle coalition (17 organizations) in Eastern Visayas, addressing technology-facilitated GBV against adolescent girls. Coalition baseline convening Oct 2026, focus on primary prevention, coordinated approaches, meaningful youth participation.',
        'next_action_if_match': 'Check Round 2 Advocate Grants (open Nov 25 2026 - Jan 6 2027) at prevention-platform.org/grants',
        'activity_fit': 0.0,
        'evidence_strength': 'strong',
        'geographic_relevance': 'in_country'
    },
    
    {
        'funder': 'Southeast Asia GBV Prevention Platform',
        'programme': 'Demonstrate & Advocate Grants - Round 1',
        'grantee': 'Asia Pacific Transgender Network (APTN, regional)',
        'year': 2025,
        'amount': None,
        'currency': 'AUD',
        'geography': ['Southeast Asia', 'Regional'],
        'grantee_location': 'Regional (Southeast Asia)',
        'implementation_countries': ['Southeast Asia (multiple countries)'],
        'populations': ['transgender people', 'trans communities'],
        'topics': ['gender-based violence', 'trans-led research', 'GBV prevention'],
        'activities_supported': ['trans-led research', 'advocacy'],
        'advocacy_type': 'research_and_advocacy',
        'award_type': 'project',
        'evidence_type': 'grantee_listing',
        'route_status': 'closed',
        'call_status': 'Round 1 closed; Round 2 open Nov 25 2026 - Jan 6 2027',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'Southeast Asia GBV Prevention Platform funded APTN (Round 1) for trans-led research and advocacy on GBV prevention',
        'source_url': 'https://www.linkedin.com/posts/southeast-asia-gbv-prevention-platform_gbvprevention-genderbasedviolence-southeastasia-activity-7483747330924613632-cmfm',
        'applicant_requirements': 'Civil society organizations, regional networks in Southeast Asia',
        'eligible_costs': 'Research, advocacy, evidence generation',
        'applicant_fit_check': 'Regional work across Southeast Asia; trans-led organizations eligible',
        'notes': 'Named in Round 1 announcement. APTN is regional trans network. Project details: trans-led research and advocacy on GBV. APTN also partner in Youth LEAD/Robert Carr Fund "Transcending Borders" project (see separate record for that funding relationship).',
        'next_action_if_match': 'Check Round 2 Advocate Grants at prevention-platform.org/grants',
        'activity_fit': 0.0,
        'evidence_strength': 'moderate',  # Grantee listing confirmed, project detail limited
        'geographic_relevance': 'regional'
    },
    
    {
        'funder': 'Southeast Asia GBV Prevention Platform',
        'programme': 'Demonstrate & Advocate Grants - Round 1',
        'grantee': 'Yayasan Jallu Nusantara (Indonesia)',
        'year': 2025,
        'amount': None,
        'currency': 'AUD',
        'geography': ['Indonesia', 'Southeast Asia'],
        'grantee_location': 'Indonesia',
        'implementation_countries': ['Indonesia'],
        'populations': ['women post-divorce'],
        'topics': ['gender-based violence', 'inequality post-divorce', 'GBV prevention'],
        'activities_supported': [],  # Specific activities not detailed in announcement
        'advocacy_type': 'prevention_work',
        'award_type': 'project',
        'evidence_type': 'grantee_listing',
        'route_status': 'closed',
        'call_status': 'Round 1 closed; Round 2 open Nov 25 2026 - Jan 6 2027',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'Southeast Asia GBV Prevention Platform funded Yayasan Jallu Nusantara (Round 1) for work on violence and inequality experienced by women after divorce',
        'source_url': 'https://www.linkedin.com/posts/southeast-asia-gbv-prevention-platform_gbvprevention-genderbasedviolence-southeastasia-activity-7483747330924613632-cmfm',
        'applicant_requirements': 'Civil society organizations in Southeast Asia',
        'eligible_costs': 'GBV prevention work (verify specifics in Round 2 call)',
        'applicant_fit_check': 'Indonesia geography; GBV prevention focus',
        'notes': 'Named in Round 1 announcement. Work addresses violence/inequality post-divorce. Specific project activities not detailed - grantee relationship established.',
        'next_action_if_match': 'Check Round 2 Advocate Grants at prevention-platform.org/grants',
        'activity_fit': 0.0,
        'evidence_strength': 'moderate',
        'geographic_relevance': 'in_country'
    },
    
    {
        'funder': 'Southeast Asia GBV Prevention Platform',
        'programme': 'Demonstrate & Advocate Grants - Round 1',
        'grantee': 'Disability Service Center (DSC, Lao PDR)',
        'year': 2025,
        'amount': None,
        'currency': 'AUD',
        'geography': ['Lao PDR', 'Southeast Asia'],
        'grantee_location': 'Lao PDR',
        'implementation_countries': ['Lao PDR'],
        'populations': ['persons with disabilities', 'women with disabilities'],
        'topics': ['disability-inclusive prevention', 'gender-based violence'],
        'activities_supported': [],  # Not detailed in announcement
        'advocacy_type': 'prevention_work',
        'award_type': 'project',
        'evidence_type': 'grantee_listing',
        'route_status': 'closed',
        'call_status': 'Round 1 closed; Round 2 open Nov 25 2026 - Jan 6 2027',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'Southeast Asia GBV Prevention Platform funded Disability Service Center (Round 1) for disability-inclusive GBV prevention work',
        'source_url': 'https://www.linkedin.com/posts/southeast-asia-gbv-prevention-platform_gbvprevention-genderbasedviolence-southeastasia-activity-7483747330924613632-cmfm',
        'applicant_requirements': 'Civil society organizations in Southeast Asia',
        'eligible_costs': 'Disability-inclusive prevention work',
        'applicant_fit_check': 'Lao PDR geography; disability-inclusive approach',
        'notes': 'Named in Round 1 announcement. Focus: disability-inclusive GBV prevention. Specific activities not detailed.',
        'next_action_if_match': 'Check Round 2 Advocate Grants at prevention-platform.org/grants',
        'activity_fit': 0.0,
        'evidence_strength': 'moderate',
        'geographic_relevance': 'regional'
    },
    
    # === EMPOWER - FY2025 GRANTEES ===
    # Source: 2025 Annual Report page 19 (grantee listings)
    
    {
        'funder': 'EMpower',
        'programme': 'EMpower Core Grantmaking',
        'grantee': 'Lunas Collective (Philippines)',
        'year': 2025,
        'amount': None,  # Not published
        'currency': 'USD',
        'geography': ['Philippines', 'Asia'],
        'grantee_location': 'Philippines',
        'implementation_countries': ['Philippines'],
        'populations': ['youth', 'marginalized youth'],
        'topics': [],  # Project details not published
        'activities_supported': [],  # Not detailed in annual report
        'advocacy_type': 'youth_support',
        'award_type': 'grant',
        'evidence_type': 'grantee_listing',
        'route_status': 'closed',  # FY2025 grantee, current status unknown
        'call_status': 'Unverified - check EMpower website for current calls',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'EMpower funded Lunas Collective as FY2025 grantee (funding relationship confirmed from annual report page 19)',
        'source_url': 'https://empowerweb.org/wp-content/uploads/2026/03/2025-EMpower-Annual-Report.pdf#page=19',
        'applicant_requirements': 'Organizations supporting marginalized youth in emerging markets',
        'eligible_costs': 'Unpublished - verify with EMpower',
        'applicant_fit_check': 'Philippines geography; youth focus required',
        'notes': 'FY2025 grantee listing from annual report. Project details and award amount not published. Funding relationship established. EMpower focus: economic wellbeing, education, health/wellbeing, protection for marginalized youth.',
        'next_action_if_match': 'Contact EMpower at empowerweb.org for current grantmaking status and application process',
        'activity_fit': 0.0,
        'evidence_strength': 'moderate',  # Listing confirmed, details unpublished
        'geographic_relevance': 'in_country'
    },
    
    {
        'funder': 'EMpower',
        'programme': 'EMpower Core Grantmaking',
        'grantee': 'PANTAY (Philippines)',
        'year': 2025,
        'amount': None,
        'currency': 'USD',
        'geography': ['Philippines', 'Asia'],
        'grantee_location': 'Philippines',
        'implementation_countries': ['Philippines'],
        'populations': ['youth', 'marginalized youth'],
        'topics': [],
        'activities_supported': [],
        'advocacy_type': 'youth_support',
        'award_type': 'grant',
        'evidence_type': 'grantee_listing',
        'route_status': 'closed',
        'call_status': 'Unverified - check EMpower website for current calls',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'EMpower funded PANTAY as FY2025 grantee (funding relationship confirmed from annual report page 19)',
        'source_url': 'https://empowerweb.org/wp-content/uploads/2026/03/2025-EMpower-Annual-Report.pdf#page=19',
        'applicant_requirements': 'Organizations supporting marginalized youth',
        'eligible_costs': 'Unpublished',
        'applicant_fit_check': 'Philippines geography; youth focus',
        'notes': 'FY2025 grantee listing from annual report. Project details not published. Funding relationship established.',
        'next_action_if_match': 'Contact EMpower for current application information',
        'activity_fit': 0.0,
        'evidence_strength': 'moderate',
        'geographic_relevance': 'in_country'
    },
    
    # === ROBERT CARR FUND / YOUTH LEAD - TRANSCENDING BORDERS ===
    # Parent project funding separate from onward seed grants
    
    {
        'funder': 'Robert Carr Fund',
        'programme': 'Robert Carr Fund Grantmaking',
        'grantee': 'Youth LEAD & Asia Pacific Transgender Network (APTN) - Transcending Borders project',
        'year': 2024,  # RFP issued 2024
        'amount': None,  # Parent project amount not disclosed in seed funding RFP
        'currency': 'USD',
        'geography': ['Asia-Pacific', 'Regional'],
        'grantee_location': 'Regional',
        'implementation_countries': ['Asia-Pacific (multiple countries)'],
        'populations': ['trans youth', 'young trans people', 'transgender communities'],
        'topics': ['trans youth participation', 'trans youth leadership', 'HIV', 'health'],
        'activities_supported': ['trans youth seed funding', 'trans youth participation', 'trans youth leadership'],
        'advocacy_type': 'trans_youth_organizing',
        'award_type': 'programme',
        'evidence_type': 'programme',
        'route_status': 'closed',  # Historical project, seed grants RFP was 2024
        'call_status': '2024 seed grants call closed; parent project ongoing',
        'route_last_checked': '2026-12-12',
        'historical_precedent': True,
        'what_established': 'Robert Carr Fund funded Youth LEAD and APTN partnership for Transcending Borders project, which included trans youth seed funding component',
        'source_url': 'https://www.youthleadap.org/application/files/6717/1445/4813/RFP_TransYouthSeedFunding_2024.pdf',
        'applicant_requirements': 'Regional trans networks (for parent project); trans-led organizations (for seed grants)',
        'eligible_costs': 'Trans youth participation, leadership, organizational strengthening',
        'applicant_fit_check': 'Trans-led; regional Asia-Pacific',
        'notes': 'RETROSPECTIVE TEST CASE COMPONENT. Youth LEAD/APTN received Robert Carr Fund support for Transcending Borders project. Project included seed grants to trans-led organizations for trans youth participation/leadership work. This is parent project funding; individual seed grants were separate awards.',
        'next_action_if_match': 'Monitor Robert Carr Fund at robertcarrfund.org for future calls; check Youth LEAD for trans youth initiatives',
        'activity_fit': 0.0,
        'evidence_strength': 'strong',
        'geographic_relevance': 'regional'
    },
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
    
    # Youth/advocate stipends and seed funding
    if any(term in brief_lower for term in ['stipend', 'pay young', 'pay advocates', 'compensate', 'honorarium', 'seed funding', 'seed grant', 'mini-grant', 'small grant to', 'youth fund']):
        needs.append({
            'activity': 'advocate_stipends',
            'description': 'Stipends, seed funding, and compensation for youth or lived-experience advocates',
            'supporting_text': extract_supporting_text(brief, ['stipend', 'pay', 'compensat', 'seed funding', 'seed grant']),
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
    
    # Policy/budget/legal advocacy
    if any(term in brief_lower for term in ['policy', 'budget', 'municipal', 'city funding', 'government', 'legal', 'law', 'reform', 'legislation', 'rights']):
        needs.append({
            'activity': 'policy_advocacy',
            'description': 'Policy advocacy, legal reform, and budget campaigns',
            'supporting_text': extract_supporting_text(brief, ['policy', 'budget', 'municipal', 'legal', 'reform', 'rights']),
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
        'advocate_stipends': ['youth advocacy', 'advocate stipends', 'stipends', 'seed funding', 'trans youth', 'youth participation', 'youth leadership'],
        'coalition_coordination': ['coalition coordination', 'coalition', 'network'],
        'policy_advocacy': ['policy', 'advocacy', 'budget advocacy', 'civic participation', 'legal capacity', 'legal reform', 'rights advocacy', 'guardianship', 'deinstitutionalization'],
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


def format_donor_brief(prospect: Dict, need: Dict, brief_context: str, applicant_country: str = None) -> str:
    """
    Format a donor-ready brief for a specific prospect.
    
    Args:
        prospect: Matched prospect (from find_advocacy_prospects results)
        need: The need being addressed
        brief_context: Original campaign brief
        applicant_country: Applicant country for fit checking
    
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
    lines.append(f"Evidence Type: {prec['evidence_type'].replace('_', ' ').title()}")
    lines.append(f"Year: {prec['year']}")
    
    if prec.get('amount'):
        lines.append(f"Amount: {prec['currency']} {prec['amount']:,}")
    else:
        lines.append("Amount: Not publicly disclosed")
    
    lines.append(f"Grantee: {prec['grantee']}")
    
    if prec['activities_supported']:
        lines.append(f"Activities Supported: {', '.join(prec['activities_supported'])}")
    else:
        lines.append("Activities Supported: Not detailed in source")
    
    lines.append(f"Geographic Relevance: {prospect['geographic_relevance'].replace('_', ' ').title()}")
    lines.append("")
    lines.append(f"Match Strength: {prospect['explanation']}")
    lines.append(f"Evidence Quality: {prec['evidence_strength'].title()}")
    lines.append("")
    lines.append("ROUTE STATUS")
    lines.append("-" * 70)
    lines.append(f"Historical Route: {prec['route_status'].replace('_', ' ').title()}")
    lines.append(f"Call Status: {prec['call_status']}")
    lines.append(f"Last Checked: {prec['route_last_checked']}")
    
    # Check for open routes from same funder
    if prec['route_status'] == 'closed':
        open_route = next(
            (r for r in CURRENT_OPEN_ROUTES 
             if r['funder'] == prec['funder'] and r['route_status'] == 'open'),
            None
        )
        
        if open_route:
            lines.append("")
            lines.append("CURRENT OPEN CALL")
            lines.append("-" * 70)
            lines.append(f"Programme: {open_route['programme']}")
            lines.append(f"Status: OPEN")
            lines.append(f"Deadline: {open_route['deadline_human']}")
            lines.append(f"Amount: {open_route['amount_range']}")
            lines.append(f"Eligible Applicants: {open_route['eligible_applicants']}")
            lines.append(f"Geography: {', '.join(open_route['geography'][:5])}")
            lines.append(f"Thematic Focus: {', '.join(open_route['thematic_focus'][:3])}")
            lines.append("")
            lines.append("APPLICANT FIT CHECK")
            lines.append("-" * 70)
            
            # Check if applicant country matches
            if applicant_country and applicant_country in open_route['geography']:
                lines.append(f"✓ Geography: {applicant_country} is in eligible geography")
            elif applicant_country:
                lines.append(f"⚠ Geography: Verify {applicant_country} eligibility with funder")
            
            lines.append("⚠ Organization type: Verify your type matches call criteria")
            lines.append("⚠ Thematic focus: Verify your work aligns with call priorities")
            lines.append("")
            lines.append("IF ELIGIBLE:")
            lines.append(f"  {open_route['next_action']}")
            lines.append("")
            lines.append(f"Note: Historical precedent from {prec['programme']} (closed).")
            lines.append(f"Current opportunity is {open_route['programme']}.")
    
    lines.append("")
    lines.append("NEXT ACTION")
    lines.append("-" * 70)
    lines.append(prec['next_action_if_match'])
    lines.append("")
    lines.append("ELIGIBILITY NOTES")
    lines.append("-" * 70)
    lines.append(f"Applicant Requirements: {prec.get('applicant_requirements', 'Check programme guidelines')}")
    lines.append(f"Applicant Fit: {prec.get('applicant_fit_check', 'Verify with programme guidelines')}")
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


# Example campaign briefs for testing - REAL RETROSPECTIVE TEST CASES
# These use actual funded projects to test whether matcher recovers known funders
# and discovers independent leads when known funder excluded
EXAMPLE_BRIEFS = {
    'indonesia_imha_deinstitutionalization': {
        'name': 'Indonesian Mental Health Association - Guardianship & Deinstitutionalization Advocacy',
        'brief': 'Yayasan Indonesian Mental Health Association advocates to end guardianship and institutionalization of persons with psychosocial disabilities. The campaign promotes supported decision-making and legal capacity reform in Indonesia.',
        'applicant_country': 'Indonesia',
        'implementation_countries': ['Indonesia'],
        'applicant_type': 'disability-led',
        'known_funder': 'Disability Rights Advocacy Fund (DRAF)',
        'known_amount': 61000,
        'known_year': 2022,
        'test_type': 'retrospective_recovery'
    },
    'philippines_fundlife_tfgbv': {
        'name': 'FundLife - Girls Got This Circle Technology-Facilitated GBV Prevention',
        'brief': 'FundLife International brings together a 17-organization coalition in Eastern Visayas (Philippines) for primary prevention of technology-facilitated gender-based violence affecting adolescent girls. The Girls Got This Circle works on baseline convening, coordinated prevention approaches, challenging harmful gender norms, and meaningful youth participation.',
        'applicant_country': 'Philippines',
        'implementation_countries': ['Philippines'],
        'applicant_type': 'coalition',
        'known_funder': 'Southeast Asia GBV Prevention Platform',
        'known_programme': 'Demonstrate & Advocate Grants - Round 1',
        'known_year': 2025,
        'test_type': 'retrospective_recovery'
    },
    'regional_aptn_trans_youth': {
        'name': 'APTN/Youth LEAD - Transcending Borders Trans Youth Participation',
        'brief': 'Asia Pacific Transgender Network (APTN) and Youth LEAD partner on Transcending Borders project, supporting trans youth participation and leadership across Asia-Pacific. The project includes seed funding to trans-led organizations for strengthening trans youth inclusion, participation, and voice.',
        'applicant_country': 'Regional',
        'implementation_countries': ['Asia-Pacific (multiple countries)'],
        'applicant_type': 'regional_network',
        'known_funder': 'Robert Carr Fund',
        'known_programme': 'Robert Carr Fund Grantmaking',
        'known_year': 2024,
        'test_type': 'retrospective_recovery'
    }
}


# Current open funding routes - VERIFIED DECEMBER 2026
# Separate from historical precedents - these are CURRENT APPLICATION OPPORTUNITIES
# Each route verified for open status, deadline, and application process
CURRENT_OPEN_ROUTES = [
    {
        'funder': 'Southeast Asia GBV Prevention Platform',
        'programme': 'Demonstrate & Advocate Grants - Round 2',
        'route_status': 'open',
        'deadline': '2027-01-06',
        'deadline_human': 'January 6, 2027',
        'application_window': 'November 25, 2026 - January 6, 2027',
        'geography': ['Southeast Asia', 'Indonesia', 'Philippines', 'Thailand', 'Vietnam', 'Myanmar', 'Cambodia', 'Lao PDR', 'Malaysia', 'Singapore'],
        'amount_range': 'AUD $7,000 - $30,000',
        'currency': 'AUD',
        'duration': 'Up to 12 months',
        'eligible_applicants': 'Civil society organizations, community groups, and networks working on gender-based violence prevention in Southeast Asia',
        'thematic_focus': ['gender-based violence prevention', 'primary prevention', 'harmful gender norms', 'GBV prevention research', 'advocacy'],
        'eligible_costs': 'Activities supporting GBV prevention, evidence generation, advocacy campaigns, coalition coordination',
        'application_process': 'Online application via prevention-platform.org/grants',
        'route_last_checked': '2026-12-12',
        'source_url': 'https://www2.fundsforngos.org/fellowships/cfas-advocate-grants-for-collaborative-actions-on-gbv-prevention/',
        'notes': 'Round 2 of Advocate Grants. Round 1 included FundLife Philippines (TFGBV coalition), APTN regional, Yayasan Jallu Indonesia, DSC Lao PDR - see historical precedents for details.',
        'next_action': 'Submit application by January 6, 2027 at prevention-platform.org/grants',
        'relevance_check_geography': True,
        'relevance_check_theme': True
    },
    {
        'funder': 'Urgent Action Fund Asia & Pacific (UAF A&P)',
        'programme': 'Rapid Response Grants',
        'route_status': 'rolling',
        'deadline': None,  # Rolling applications
        'deadline_human': 'Rolling',
        'application_window': 'Year-round (72-hour decision turnaround)',
        'geography': ['Asia', 'Pacific Islands', 'Regional'],
        'amount_range': 'Up to USD $5,000',
        'currency': 'USD',
        'duration': 'Rapid response (72hr turnaround)',
        'eligible_applicants': 'Women, girls, transgender, and non-binary human rights defenders; feminist activists and organizations',
        'thematic_focus': ['women human rights defenders', 'feminist organizing', 'rapid response', 'emergency support', 'movement building'],
        'eligible_costs': 'Rapid response needs, emergency support, security, advocacy actions',
        'application_process': 'Online application at uafanp.org/what-we-do',
        'route_last_checked': '2026-12-12',
        'source_url': 'https://uafanp.org/what-we-do',
        'notes': 'Rapid response fund for feminist activists and women human rights defenders across Asia & Pacific. 72-hour decision turnaround. Covers emergency and urgent advocacy needs.',
        'next_action': 'Apply at uafanp.org/what-we-do for rapid response needs',
        'relevance_check_geography': True,
        'relevance_check_theme': True
    },
    {
        'funder': 'National Endowment for Democracy (NED)',
        'programme': 'Democracy Grants',
        'route_status': 'rolling',
        'deadline': None,
        'deadline_human': 'Rolling',
        'application_window': 'Year-round',
        'geography': ['Global', 'Asia', 'Pacific'],
        'amount_range': 'Varies (typically $50,000 - $300,000)',
        'currency': 'USD',
        'duration': '12-24 months',
        'eligible_applicants': 'NGOs, civil society groups working on democracy, governance, human rights',
        'thematic_focus': ['democracy', 'governance', 'human rights', 'civic participation', 'rule of law', 'accountability'],
        'eligible_costs': 'Democracy-strengthening activities, advocacy, civic education, monitoring, coalition work',
        'application_process': 'Online inquiry form at ned.org/apply-for-grant/en/',
        'route_last_checked': '2026-12-12',
        'source_url': 'https://www.ned.org/apply-for-grant/en/',
        'notes': 'Rolling applications. Focus on democracy, governance, human rights. Typically larger grants ($50K+). Check regional programme officers for Asia & Pacific priorities.',
        'next_action': 'Submit inquiry at ned.org/apply-for-grant/en/ - regional officers review for fit',
        'relevance_check_geography': True,
        'relevance_check_theme': True
    }
]
