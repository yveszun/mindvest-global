import pandas as pd
import streamlit as st
from pathlib import Path
from scoring import rank_opportunities, funding_gap

ROOT = Path(__file__).parent / 'data'
def load(name):
    return pd.read_csv(ROOT / f'{name}.csv')

# Detect available dataset for status banner
def get_dataset_status():
    """Determine which Wellcome dataset is available."""
    full_data = ROOT / 'wellcome_full_analytical.csv'
    legacy_data = ROOT / 'wellcome_awards_imported.csv'
    
    if full_data.exists():
        df = pd.read_csv(full_data)
        # Verify it's the full dataset by checking row count and amount
        if len(df) >= 20000 and df['amount_gbp'].sum() > 1e10:
            return 'full', len(df), df['amount_gbp'].sum()
    
    if legacy_data.exists():
        df = pd.read_csv(legacy_data)
        return 'legacy', len(df), df['amount_gbp'].sum()
    
    return 'none', 0, 0

dataset_status, record_count, total_amount = get_dataset_status()

funders, investments, opportunities = load('funders'), load('investments'), load('opportunities')
needs, links, evidence = load('needs'), load('theme_links'), load('evidence')
st.set_page_config(page_title='MindVest Global', page_icon='🧠', layout='wide')
st.title('MindVest Global')

# Conditional banner based on actual loaded dataset
if dataset_status == 'full':
    st.caption(f'Mental health investment intelligence | Bundled: Complete official Wellcome grants ({record_count:,} records, 2000-2026) + clearly labeled synthetic modules')
    st.info(f'📊 BUNDLED DATASET: {record_count:,} official Wellcome grants (£{total_amount/1e9:.1f} billion, 2000-2026, amount > £0). Award-Level Explorer displays bundled data by default; uploaded alternatives are clearly indicated. Mental health keyword candidates (2,489) are unreviewed.')
elif dataset_status == 'legacy':
    st.caption('Mental health investment intelligence | Bundled: Demonstration extract + clearly labeled synthetic modules')
    st.error(f'⚠️ BUNDLED LEGACY EXTRACT: Only {record_count:,} records bundled (demonstration extract, not representative). Run PYTHONPATH=./lib python import_full_wellcome.py to upgrade to the complete 23,942-record dataset.')
else:
    st.caption('Mental health investment intelligence | Clearly labeled synthetic modules')
    st.warning('⚠️ NO BUNDLED WELLCOME DATA: Award-Level Explorer requires dataset. Upload official Wellcome grants spreadsheet or run import pipeline.')

st.warning('SYNTHETIC: Funder Discovery, Behavioral Intelligence, Capital Gaps and Prospect Dossier use fictional data. No BehaviorGPT calls are made.')
page = st.sidebar.radio('Explore', ['Prepare a donor brief', 'Find advocacy funders', 'Prepare a GC8 reprogramming brief', 'Verified Evidence', 'Award-Level Explorer', 'Mental Health Triage', 'Classification Validation', 'Overview', 'Funder Discovery', 'Behavioral Intelligence', 'Capital Gaps', 'Prospect Dossier', 'BehaviorGPT Readiness'])

if page == 'Prepare a donor brief':
    st.header('Prepare a donor brief')
    st.caption('Match your project to verified public precedents from Comic Relief, EMpower, and ICONIQ\'s Youth Mental Wellbeing Co-Lab')
    st.info('✓ VERIFIED PRECEDENTS: All records sourced from official funder announcements and publications. Amounts and dates verified where publicly disclosed.')
    
    from donor_brief import generate_donor_brief, format_brief_as_text, VERIFIED_PRECEDENTS
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        description = st.text_area(
            'Project description',
            height=100,
            placeholder='Describe your project briefly (what you want to do, who you serve, what change you seek)...'
        )
    
    with col2:
        country = st.text_input('Country', 'Philippines')
        
        if st.button('Try an example', use_container_width=True):
            description = "A Filipino youth-led organisation wants to pilot peer support for adolescents and advocate for its city to fund the programme long term."
            country = "Philippines"
            st.rerun()
    
    # Show verified precedents database
    with st.expander('View verified precedents database'):
        st.caption(f'{len(VERIFIED_PRECEDENTS)} verified public records available')
        precedents_df = pd.DataFrame([
            {
                'Funder': p['funder'],
                'Programme': p['programme'],
                'Grantee': p['grantee'],
                'Year': p['year'],
                'Amount': f"{p['currency']} {p['amount']:,}" if p['amount'] else 'Not disclosed',
                'Geography': ', '.join(p['geography'][:2]),
                'Award Type': p['award_type'].title(),
                'Source': p['source_url']
            }
            for p in VERIFIED_PRECEDENTS
        ])
        st.dataframe(precedents_df, hide_index=True, use_container_width=True)
        st.caption('⚠️ Programme-level records confirm funder relationship but not individual award eligibility. Project-level awards are specific grants.')
    
    if description:
        brief = generate_donor_brief(description, country)
        
        st.subheader('Donor Brief Results')
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric('Funding needs identified', brief['total_needs'])
        with col2:
            st.metric('Needs with verified precedent', brief['needs_with_precedent'])
        
        # Display each need and its matches
        for idx, result in enumerate(brief['needs'], 1):
            need = result['need']
            
            st.markdown(f"### Need {idx}: {need['intervention'].title()}")
            st.caption(f"Type: {need['need_type'].title()}")
            
            if result['has_precedent']:
                # Separate matches into recommendations vs related funding
                recommendations = []
                related_funding = []
                
                for match in result['matches']:
                    # Use explicit classification from matching logic
                    classification = match.get('classification', 'related_context')
                    
                    if classification in ['direct_support', 'organizational_precedent']:
                        recommendations.append(match)
                    else:
                        related_funding.append(match)
                
                # Show recommendations
                if recommendations:
                    st.success(f"✓ {len(recommendations)} verified precedent(s) that support this ask")
                    
                    for match_idx, match in enumerate(recommendations, 1):
                        prec = match['precedent']
                        
                        with st.container():
                            st.markdown(f"**Precedent {match_idx}**: {prec['funder']} — {prec['programme']}")
                            
                            # Opening ask
                            ask = f"Support {need['intervention']} for {', '.join(need['populations'])} in {country}"
                            st.write(f"*Opening ask:* {ask}")
                            
                            # Named precedent and source
                            # Special handling for Grassroot Soccer
                            if 'Grassroot Soccer' in prec['grantee']:
                                st.write(f"**Named precedent:** {prec['grantee']} ({prec['year']})")
                                st.write(f"**Award details:** Unrestricted 5-year funding to organization (one of 25 grantees in $112M Co-Lab)")
                                st.write(f"**Organization's work:** Grassroot Soccer runs peer support programs including MindSKILLZ")
                                st.info("Note: This is unrestricted funding to an organization that runs peer support work. The award does not fund MindSKILLZ specifically.")
                            else:
                                st.write(f"**Named precedent:** {prec['grantee']} ({prec['year']})")
                            
                            if prec['amount']:
                                st.write(f"**Amount:** {prec['currency']} {prec['amount']:,}")
                            else:
                                st.write(f"**Amount:** Not publicly disclosed")
                            
                            # What it supports
                            st.write(f"**What this supports:** {match['explanation']}")
                            
                            # Route to funding
                            route_status = "✓ Confirmed open" if prec['route_verified'] else "⚠️ Unverified"
                            route_color = "green" if prec['route_verified'] else "orange"
                            st.markdown(f"**Route to funding:** :{route_color}[{route_status}]")
                            
                            # Country fit
                            country_in_geo = country in prec['geography']
                            if country_in_geo:
                                st.write(f"**Country fit:** ✓ {prec['funder']} has confirmed work in {country}")
                            elif 'Global' in ' '.join(prec['geography']):
                                st.write(f"**Country fit:** {prec['funder']} works globally; {country} eligibility to be confirmed")
                            else:
                                st.write(f"**Country fit:** Precedent from {prec['geography'][0]}; can inform {country} ask but does not establish eligibility")
                            
                            # Source link
                            st.markdown(f"[View source]({prec['source_url']})")
                            
                            st.divider()
                else:
                    st.warning(f"⚠️ No verified precedent found for this specific ask")
                
                # Show related funding separately
                if related_funding:
                    with st.expander(f"Related funding ({len(related_funding)} record(s)) - context only"):
                        st.caption("These awards provide context but do not directly support this specific ask.")
                        
                        for match_idx, match in enumerate(related_funding, 1):
                            prec = match['precedent']
                            st.write(f"**{match_idx}. {prec['funder']} — {prec['grantee']}** ({prec['year']})")
                            st.write(f"   {match['explanation']}")
                            st.write(f"   [Source]({prec['source_url']})")
                            st.write("")
            else:
                st.warning(f"⚠️ No verified precedent found for {need['intervention']}")
                
                # Special message for municipal budget advocacy
                if need['intervention'] == 'advocacy' and ('city' in brief['description'].lower() or 'municipal' in brief['description'].lower()):
                    st.error("**Municipal budget advocacy:** No verified precedent found in the portfolios reviewed (Comic Relief, EMpower, ICONIQ, Wellcome).")
                    st.write("Consider:")
                else:
                    st.write("Consider:")
                
                st.write("- Searching for similar projects in adjacent sectors")
                st.write("- Contacting local funders about priorities")
                st.write("- Connecting with peer organizations for referrals")
        
        # Plain text export
        st.subheader('Export Brief')
        text_brief = format_brief_as_text(brief)
        st.download_button(
            'Download as plain text',
            data=text_brief,
            file_name=f'donor_brief_{country.lower().replace(" ", "_")}.txt',
            mime='text/plain',
            use_container_width=True
        )
        
        with st.expander('Preview plain text'):
            st.code(text_brief, language=None)
        
        st.divider()
        st.caption('**Methodology:** Transparent, deterministic matching on intervention type, population, topic, and geography. Advocacy precedents support policy/budget asks; they do not establish eligibility for direct service funding.')
        st.caption('**Limitations:** Database contains curated verified records only. Many funders do not publish individual grant details. Absence of a precedent does not mean funding is unavailable.')


elif page == 'Find advocacy funders':
    st.header('Find advocacy funders across Asia-Pacific')
    st.caption('Match your advocacy campaign to verified funding precedents. Focus on activities and costs, not just topics.')
    
    # Coverage warning
    st.info('✓ REAL DATA: 15 verified precedents from official sources (DRF, DRAF, GBV Platform, EMpower, Robert Carr, Comic Relief, ICONIQ). All routes verified December 2026. 3 current open routes documented.')
    
    from advocacy_finder import (
        find_advocacy_prospects,
        format_donor_brief,
        EXAMPLE_BRIEFS,
        VERIFIED_ADVOCACY_PRECEDENTS,
        CURRENT_OPEN_ROUTES
    )
    
    # Input section
    st.subheader('Campaign Details')
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        brief = st.text_area(
            'Campaign brief',
            height=150,
            placeholder='Describe your advocacy campaign: what you want to achieve, who you serve, what activities need funding...',
            help='Include specific activities: stipends, coalition coordination, policy work, mobilization, etc.'
        )
    
    with col2:
        applicant_country = st.selectbox(
            'Lead applicant country',
            ['Philippines', 'Thailand', 'Indonesia', 'India', 'Vietnam', 'Malaysia', 'Other'],
            help='Where is the lead applicant organization based?'
        )
        
        applicant_type = st.selectbox(
            'Organization type',
            ['Youth-led', 'Coalition/Network', 'Grassroots', 'NGO', 'Community group', 'Other']
        )
    
    # Multi-country option
    is_multi_country = st.checkbox('Multi-country campaign')
    implementation_countries = None
    if is_multi_country:
        impl_countries_input = st.text_input(
            'Implementation countries (comma-separated)',
            placeholder='Philippines, Thailand, Indonesia',
            help='List all countries where the campaign will take place'
        )
        if impl_countries_input:
            implementation_countries = [c.strip() for c in impl_countries_input.split(',')]
    
    # Example buttons
    st.write('**Try a real retrospective case:**')
    ex_col1, ex_col2, ex_col3 = st.columns(3)
    
    with ex_col1:
        if st.button('Indonesian MHA (DRAF 2022)', use_container_width=True):
            example = EXAMPLE_BRIEFS['indonesia_imha_deinstitutionalization']
            st.session_state['example_brief'] = example['brief']
            st.session_state['example_country'] = example['applicant_country']
            st.session_state['example_type'] = example['applicant_type']
            st.session_state['example_known_funder'] = example.get('known_funder')
            st.session_state['current_example'] = 'indonesia_imha_deinstitutionalization'
            st.rerun()
    
    with ex_col2:
        if st.button('FundLife TFGBV (GBV Platform 2025)', use_container_width=True):
            example = EXAMPLE_BRIEFS['philippines_fundlife_tfgbv']
            st.session_state['example_brief'] = example['brief']
            st.session_state['example_country'] = example['applicant_country']
            st.session_state['example_type'] = example['applicant_type']
            st.session_state['example_known_funder'] = example.get('known_funder')
            st.session_state['current_example'] = 'philippines_fundlife_tfgbv'
            st.rerun()
    
    with ex_col3:
        if st.button('APTN Trans Youth (Robert Carr 2024)', use_container_width=True):
            example = EXAMPLE_BRIEFS['regional_aptn_trans_youth']
            st.session_state['example_brief'] = example['brief']
            st.session_state['example_country'] = example['applicant_country']
            st.session_state['example_type'] = example['applicant_type']
            st.session_state['example_known_funder'] = example.get('known_funder')
            st.session_state['current_example'] = 'regional_aptn_trans_youth'
            st.rerun()
    
    # Apply example if set
    if 'example_brief' in st.session_state:
        brief = st.session_state.pop('example_brief')
    if 'example_country' in st.session_state:
        applicant_country = st.session_state.pop('example_country')
    if 'example_type' in st.session_state:
        applicant_type = st.session_state.pop('example_type')
    known_funder = st.session_state.pop('example_known_funder', None)
    
    # View database
    with st.expander('View verified precedents database'):
        st.caption(f'{len(VERIFIED_ADVOCACY_PRECEDENTS)} verified advocacy precedents')
        prec_df = pd.DataFrame([
            {
                'Funder': p['funder'],
                'Programme': p['programme'],
                'Grantee': p['grantee'],
                'Year': p['year'],
                'Activities': ', '.join(p['activities_supported'][:2]),
                'Geography': ', '.join(p['implementation_countries'][:2]),
                'Route': p['route_status'].replace('_', ' ').title(),
                'Source': p['source_url']
            }
            for p in VERIFIED_ADVOCACY_PRECEDENTS
        ])
        st.dataframe(prec_df, hide_index=True, use_container_width=True)
    
    # Run search
    if brief:
        results = find_advocacy_prospects(
            brief,
            applicant_country,
            implementation_countries,
            applicant_type
        )
        
        st.divider()
        st.subheader('Funding Prospects')
        
        if results['total_needs'] == 0:
            st.warning('No funding needs identified. Add details about specific activities or costs.')
        else:
            # Summary metrics
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric('Campaign needs', results['total_needs'])
            with col2:
                total_matches = sum(len(r['matches']) for r in results['needs'])
                st.metric('Total prospects', total_matches)
            with col3:
                strong_matches = sum(
                    1 for r in results['needs']
                    for m in r['matches']
                    if m['classification'] == 'direct_support'
                )
                st.metric('Direct support', strong_matches)
            
            # Coverage note
            st.info(results['coverage_note'])
            
            # Show prospects by need
            for idx, result in enumerate(results['needs'], 1):
                need = result['need']
                
                st.markdown(f"### {idx}. {need['description']}")
                st.caption(f"Activity: {need['activity'].replace('_', ' ').title()} | Priority: {need['priority'].title()}")
                
                if result['has_precedent']:
                    # Separate by classification
                    recommendations = [m for m in result['matches'] if m['classification'] == 'direct_support']
                    related = [m for m in result['matches'] if m['classification'] != 'direct_support']
                    
                    # Show recommendations
                    if recommendations:
                        st.success(f"✓ {len(recommendations)} direct support precedent(s)")
                        
                        for m_idx, match in enumerate(recommendations, 1):
                            prec = match['precedent']
                            
                            with st.container():
                                # Header with funder and route status
                                col_a, col_b = st.columns([3, 1])
                                
                                with col_a:
                                    st.markdown(f"**{prec['funder']}** — {prec['programme']}")
                                
                                with col_b:
                                    # Route status badge
                                    if prec['route_status'] == 'closed':
                                        st.error('Historical')
                                    elif prec['route_status'] == 'open':
                                        st.success('✓ OPEN')
                                    elif prec['route_status'] == 'rolling':
                                        st.info('Rolling')
                                
                                # Named award or grantee
                                st.write(f"**Named {prec['evidence_type'].replace('_', ' ')}:** {prec['grantee']} ({prec['year']})")
                                
                                # Amount if available
                                if prec['amount']:
                                    st.write(f"**Amount:** {prec['currency']} {prec['amount']:,}")
                                else:
                                    st.write(f"**Amount:** Not publicly disclosed")
                                
                                # What source establishes
                                st.write(f"**What source establishes:** {prec['what_established']}")
                                
                                # Supported activities
                                if prec['activities_supported']:
                                    st.write(f"**Activities documented:** {', '.join(prec['activities_supported'])}")
                                else:
                                    st.write(f"**Activities documented:** Not detailed in source (grantee relationship only)")
                                
                                # Match explanation
                                st.write(f"**Match to your campaign:** {match['explanation']}")
                                
                                # Application status
                                st.write(f"**Application status:** {prec['call_status']}")
                                
                                # Applicant fit
                                st.write(f"**Applicant fit:** {prec['applicant_fit_check']}")
                                
                                # Next action - conditional on route status and open routes
                                if prec['route_status'] == 'closed':
                                    # Check if there's an open route from same funder
                                    open_route = next(
                                        (r for r in CURRENT_OPEN_ROUTES 
                                         if r['funder'] == prec['funder'] and r['route_status'] == 'open'),
                                        None
                                    )
                                    
                                    if open_route:
                                        st.success(f"**🎯 Open call available:** {open_route['programme']}")
                                        st.info(f"**Deadline:** {open_route['deadline_human']} | **Amount:** {open_route['amount_range']}")
                                        
                                        # Show unresolved applicant fit criteria
                                        st.write("**Eligibility from call:**")
                                        st.write(f"- Applicants: {open_route['eligible_applicants']}")
                                        st.write(f"- Geography: {', '.join(open_route['geography'][:5])}")
                                        st.write(f"- Thematic focus: {', '.join(open_route['thematic_focus'][:3])}")
                                        
                                        # Determine if we can say "Submit application" or need "check fit"
                                        # For FundLife: geography matches (Philippines), theme matches (GBV), type matches (coalition)
                                        # But without seeing actual call criteria, show conditional language
                                        can_confirm_fit = False
                                        unresolved = []
                                        
                                        # Check geography
                                        if applicant_country not in open_route['geography']:
                                            unresolved.append("country eligibility")
                                        
                                        # Check if we have enough info to confirm fit
                                        # For now, always show check fit unless explicitly confirmed
                                        if unresolved or not prec.get('applicant_requirements'):
                                            st.warning(f"**📋 Check applicant fit:** Verify eligibility requirements in call documentation")
                                            if unresolved:
                                                st.caption(f"Unresolved: {', '.join(unresolved)}")
                                            st.write(f"**If eligible:** {open_route['next_action']}")
                                        else:
                                            st.success(f"**Next action:** {open_route['next_action']}")
                                        
                                        st.caption(f"Note: This precedent is from {prec['programme']} (closed). Current opportunity is {open_route['programme']}.")
                                    else:
                                        st.write(f"**Next action:** {prec['next_action_if_match']}")
                                elif prec['route_status'] == 'open':
                                    st.success(f"**🎯 Pursue now:** {prec['next_action_if_match']}")
                                elif prec['route_status'] == 'rolling':
                                    # Check if UAF for conditional language
                                    if 'Urgent Action Fund' in prec['funder'] or 'UAF' in prec['funder']:
                                        st.info(f"**Conditional route:** UAF A&P rapid response (up to $5K, 72hr decision). Condition: Urgent/emergency advocacy need by feminist/trans human rights defenders.")
                                    else:
                                        st.info(f"**Next action:** {prec['next_action_if_match']}")
                                else:
                                    st.write(f"**Next action:** {prec['next_action_if_match']}")
                                
                                # Source link
                                st.markdown(f"**Source:** [View documentation]({prec['source_url']})")
                                
                                # Prepare brief button
                                if st.button(f"Generate donor brief", key=f"brief_{idx}_{m_idx}"):
                                    donor_brief_text = format_donor_brief(match, need, brief, applicant_country)
                                    st.session_state[f'donor_brief_{idx}_{m_idx}'] = donor_brief_text
                                
                                # Show brief if generated
                                if f'donor_brief_{idx}_{m_idx}' in st.session_state:
                                    with st.expander('📄 View generated donor brief'):
                                        brief_text = st.session_state[f'donor_brief_{idx}_{m_idx}']
                                        st.text_area('', brief_text, height=400, key=f'brief_text_{idx}_{m_idx}')
                                        st.download_button(
                                            'Download brief',
                                            data=brief_text,
                                            file_name=f'donor_brief_{prec["funder"].lower().replace(" ", "_")}.txt',
                                            key=f'download_{idx}_{m_idx}'
                                        )
                                
                                st.divider()
                    else:
                        st.warning('No direct support precedents found')
                    
                    # Show related
                    if related:
                        with st.expander(f"Related precedents ({len(related)}) - context only"):
                            st.caption("These precedents provide context but don't directly support this specific activity.")
                            for m_idx, match in enumerate(related, 1):
                                prec = match['precedent']
                                st.write(f"**{m_idx}. {prec['funder']}** — {prec['grantee']} ({prec['year']})")
                                st.write(f"   Evidence: {prec['evidence_type'].replace('_', ' ')}")
                                st.write(f"   {match['explanation']}")
                                st.write(f"   [Source]({prec['source_url']})")
                                st.write("")
                else:
                    st.warning(f"No precedents found for {need['activity'].replace('_', ' ')}")
                    st.write("**Recommendations:**")
                    st.write("- Expand search to adjacent sectors and activities")
                    st.write("- Contact regional networks for referrals")
                    st.write("- Consider partnership with organizations that have funder relationships")
                
                st.divider()
            
            # Independent Discovery Comparison (for retrospective test cases)
            if known_funder:
                st.subheader('🔍 Independent Discovery Analysis')
                st.caption(f'Retrospective test case: Excluding known funder "{known_funder}" to discover independent leads')
                
                # Filter out known funder and related records
                filtered_precedents = []
                for p in VERIFIED_ADVOCACY_PRECEDENTS:
                    # Exclude known funder
                    if known_funder in p['funder']:
                        continue
                    # Exclude related records from same programme  
                    if 'known_programme' in EXAMPLE_BRIEFS.get(st.session_state.get('current_example', ''), {}) and \
                       EXAMPLE_BRIEFS[st.session_state.get('current_example', '')]['known_programme'] in p['programme']:
                        continue
                    filtered_precedents.append(p)
                
                st.info(f"Testing against {len(filtered_precedents)} remaining precedents (excluded {len(VERIFIED_ADVOCACY_PRECEDENTS) - len(filtered_precedents)} known/related records)")
                
                # Run topic-only baseline (simulate by extracting topics from brief)
                brief_lower = brief.lower()
                topic_keywords = []
                for word in ['mental health', 'disability', 'rights', 'youth', 'trans', 'gender', 'violence', 'advocacy']:
                    if word in brief_lower:
                        topic_keywords.append(word)
                
                # Collect unique leads
                topic_leads = {}  # funder -> (precedent, score, reason)
                activity_leads = {}  # funder -> (precedent, score, reason, activity_match)
                
                for prec in filtered_precedents:
                    # Topic baseline - match on topics only
                    topic_score = 0
                    topic_reasons = []
                    for keyword in topic_keywords:
                        for topic in prec.get('topics', []):
                            if keyword in topic.lower():
                                topic_score += 0.1
                                topic_reasons.append(f"topic: {topic}")
                                break
                    
                    # Geographic bonus
                    if applicant_country in prec.get('implementation_countries', []):
                        topic_score += 0.3
                        topic_reasons.append(f"{applicant_country} precedent")
                    elif any('Asia' in g or 'Regional' in g for g in prec.get('geography', [])):
                        topic_score += 0.15
                        topic_reasons.append("regional Asia-Pacific")
                    
                    if topic_score > 0.15:  # Threshold
                        funder_key = prec['funder']
                        if funder_key not in topic_leads or topic_score > topic_leads[funder_key][1]:
                            topic_leads[funder_key] = (prec, topic_score, '; '.join(topic_reasons[:2]))
                
                # Activity matching - use actual matcher results
                import advocacy_finder
                original_precedents = advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS
                advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS = filtered_precedents
                
                try:
                    discovery_results = find_advocacy_prospects(
                        brief,
                        applicant_country,
                        implementation_countries,
                        applicant_type
                    )
                    
                    for result in discovery_results['needs']:
                        for match in result['matches']:
                            prec = match['precedent']
                            funder_key = prec['funder']
                            if funder_key not in activity_leads or match['score'] > activity_leads[funder_key][1]:
                                activity_match = match['classification'] == 'direct_support'
                                activity_leads[funder_key] = (prec, match['score'], match['explanation'], activity_match)
                
                finally:
                    advocacy_finder.VERIFIED_ADVOCACY_PRECEDENTS = original_precedents
                
                # Display comparison side by side
                st.markdown("### Discovery Comparison")
                
                col_baseline, col_activity = st.columns(2)
                
                with col_baseline:
                    st.markdown("**Topic + Geography Baseline**")
                    st.caption(f"{len(topic_leads)} unique leads")
                    
                    for idx, (funder, (prec, score, reason)) in enumerate(sorted(topic_leads.items(), key=lambda x: x[1][1], reverse=True)[:5], 1):
                        with st.container():
                            st.write(f"**{idx}. {funder}**")
                            st.caption(f"Score: {score:.2f}")
                            st.write(f"Match: {reason}")
                            st.write(f"Route: {prec['route_status']}")
                            st.caption(f"[Source]({prec['source_url']})")
                            st.write("")
                
                with col_activity:
                    st.markdown("**Activity Matching**")
                    st.caption(f"{len(activity_leads)} unique leads")
                    
                    # Identify what activity matcher surfaced that baseline missed
                    activity_only = set(activity_leads.keys()) - set(topic_leads.keys())
                    
                    for idx, (funder, (prec, score, reason, is_activity_match)) in enumerate(sorted(activity_leads.items(), key=lambda x: x[1][1], reverse=True)[:5], 1):
                        with st.container():
                            if funder in activity_only:
                                st.write(f"**{idx}. {funder}** ⭐ *Activity-only*")
                            else:
                                st.write(f"**{idx}. {funder}**")
                            st.caption(f"Score: {score:.2f}")
                            st.write(f"Match: {reason}")
                            if is_activity_match:
                                st.success("✓ Direct activity support")
                            st.write(f"Route: {prec['route_status']}")
                            st.caption(f"[Source]({prec['source_url']})")
                            st.write("")
                
                # Analysis
                st.markdown("### What Activity Matching Added")
                
                if activity_only:
                    st.success(f"✓ Found {len(activity_only)} leads baseline missed:")
                    for funder in list(activity_only)[:3]:
                        prec, score, reason, is_activity = activity_leads[funder]
                        st.write(f"- **{funder}**: {reason}")
                else:
                    st.info("Both methods found the same funders")
                
                # Check if ranking changed
                topic_top3 = list(sorted(topic_leads.items(), key=lambda x: x[1][1], reverse=True)[:3])
                activity_top3 = list(sorted(activity_leads.items(), key=lambda x: x[1][1], reverse=True)[:3])
                
                if [f for f, _ in topic_top3] != [f for f, _ in activity_top3]:
                    st.info("📊 Ranking changed between methods")
                    st.write("Topic baseline top 3:", [f for f, _ in topic_top3])
                    st.write("Activity matching top 3:", [f for f, _ in activity_top3])
                
                st.divider()
            
            # Overall next steps
            st.subheader('Next Steps Summary')
            
            all_prospects = [
                (result['need'], match)
                for result in results['needs']
                for match in result['matches']
            ]
            
            # Group by action priority
            pursue_now = [p for p in all_prospects if p[1]['precedent']['route_status'] == 'open']
            research_further = [p for p in all_prospects if p[1]['precedent']['route_status'] == 'research_needed']
            parked = [p for p in all_prospects if p[1]['precedent']['route_status'] == 'closed']
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric('Pursue now', len(pursue_now))
                if pursue_now:
                    for need, match in pursue_now[:2]:
                        st.caption(f"• {match['precedent']['funder']}")
            
            with col2:
                st.metric('Research further', len(research_further))
                if research_further:
                    for need, match in research_further[:2]:
                        st.caption(f"• {match['precedent']['funder']}")
            
            with col3:
                st.metric('Parked', len(parked))
                st.caption('Routes closed or low priority')
            
            st.divider()
            st.caption('**Methodology:** Activity-based matching prioritizes what the campaign does (stipends, coordination, mobilization, policy reform) over general topics. Geographic relevance considers in-country, regional, and cross-country precedents separately.')
            st.caption('**Coverage:** 15 verified precedents from 8 funders (DRF, DRAF, GBV Platform, EMpower, Robert Carr, Comic Relief, ICONIQ). All routes verified December 2026. See documentation for expansion roadmap.')

elif page == 'Prepare a GC8 reprogramming brief':
    st.header('Prepare a GC8 reprogramming brief')
    st.caption('Document mental health activities proposed then reduced or removed from Global Fund grants')
    st.info('✓ EVIDENCE-BASED: Uses reviewer-approved cases from GC8 survey. Tracks evidence labels (Reported/Confirmed/Documented).')
    
    from gc8_reprogramming_brief import GC8ReprogrammingCase, format_reprogramming_brief, CostItem
    
    st.markdown("""
    **Purpose**: Create one-page briefs for reintroducing cut mental health activities into Global Fund grants.
    
    **Workflow**:
    1. Reviewer approves a case from survey analysis
    2. Enter case details with evidence labels
    3. Add cost estimates (pending country team input)
    4. Export brief with clear labels for what's verified vs. needs confirmation
    """)
    
    # Case identification
    st.subheader('1. Case Identification')
    
    col1, col2 = st.columns(2)
    with col1:
        case_id = st.text_input('Case ID', 'CASE_001', help='From survey review shortlist')
        country = st.text_input('Country', help='Grant country')
    
    with col2:
        prepared_by = st.text_input('Prepared by', 'MindVest GC8 workflow')
    
    # Activity details
    st.subheader('2. Activity Details')
    
    activity_description = st.text_area(
        'What would this activity do?',
        height=100,
        placeholder='Describe the mental health activity - what it would do, how it would work...',
        help='Be specific about the intervention model'
    )
    
    col1, col2 = st.columns(2)
    with col1:
        target_population = st.text_input(
            'Who would it serve?',
            placeholder='e.g., TB patients with depression symptoms',
            help='Target population for the activity'
        )
    
    with col2:
        hiv_tb_outcome = st.text_input(
            'HIV/TB outcome it aims to support',
            placeholder='e.g., improve TB treatment adherence',
            help='Link to Global Fund disease outcomes'
        )
    
    # What changed
    st.subheader('3. What Happened')
    
    what_was_proposed = st.text_area(
        'What was proposed?',
        height=80,
        placeholder='Describe what was in the original proposal or discussion...'
    )
    
    col1, col2 = st.columns([2, 1])
    with col1:
        what_changed = st.text_area(
            'What changed?',
            height=80,
            placeholder='Was it: proposed then removed, proposed then reduced, discussed but never included, or something else?',
            help='Be clear about what happened'
        )
    
    with col2:
        change_evidence_label = st.selectbox(
            'Evidence label',
            ['Reported in survey', 'Confirmed by country team', 'Documented in grant materials', 'To be verified']
        )
    
    change_source = st.text_input(
        'Where did this account come from?',
        placeholder='e.g., Survey response from Country Coordinator, Email from PR, Grant proposal document',
        help='Cite the source'
    )
    
    # Grant entry point
    st.subheader('4. Candidate Grant Entry Point')
    
    grant_entry_point = st.text_input(
        'Grant route',
        placeholder='e.g., GC8 Additional Investment Request, GC8 Reprogramming Window, Next grant cycle',
        help='How could this be reintroduced?'
    )
    
    col1, col2 = st.columns(2)
    with col1:
        grant_source_link = st.text_input(
            'Source link (optional)',
            placeholder='https://...',
            help='Link to grant guidance or call documentation'
        )
    
    with col2:
        grant_fit_to_check = st.text_input(
            'What needs to be checked?',
            value='To be verified: eligibility and submission window',
            help='What remains unclear about this route'
        )
    
    # Costs
    st.subheader('5. Estimated Costs')
    st.caption('Leave blank until country team provides budget details')
    
    num_cost_items = st.number_input('Number of cost items', min_value=0, max_value=10, value=0)
    
    cost_items_data = []
    if num_cost_items > 0:
        for i in range(num_cost_items):
            st.markdown(f"**Cost Item {i+1}**")
            col1, col2, col3, col4, col5 = st.columns([3, 1, 1, 1, 1])
            
            with col1:
                desc = st.text_input(f'Description #{i+1}', key=f'cost_desc_{i}')
            with col2:
                qty = st.number_input(f'Quantity', min_value=0.0, value=0.0, key=f'cost_qty_{i}')
            with col3:
                unit = st.text_input(f'Unit', value='', key=f'cost_unit_{i}')
            with col4:
                unit_cost = st.number_input(f'Unit cost', min_value=0.0, value=0.0, key=f'cost_unit_cost_{i}')
            with col5:
                currency = st.selectbox(f'Currency', ['USD', 'EUR', 'GBP', 'Local'], key=f'cost_currency_{i}')
            
            total = qty * unit_cost if qty and unit_cost else 0.0
            
            cost_items_data.append({
                'description': desc,
                'quantity': qty if qty > 0 else None,
                'unit': unit if unit else None,
                'unit_cost': unit_cost if unit_cost > 0 else None,
                'currency': currency,
                'total': total if total > 0 else None
            })
    
    cost_evidence_label = st.selectbox(
        'Cost evidence',
        ['To be provided by country team', 'Provided by country team', 'From grant budget document']
    )
    
    # Next steps
    st.subheader('6. Next Steps')
    
    next_decision = st.text_area(
        'What decision is needed?',
        placeholder='e.g., Whether to pursue GC8 reprogramming or wait for next grant cycle',
        height=60
    )
    
    col1, col2 = st.columns(2)
    with col1:
        who_needs_involved = st.text_input(
            'Who needs to be involved?',
            placeholder='e.g., Country CCM, Global Fund FPM, MoH mental health focal point'
        )
    
    with col2:
        specific_question = st.text_input(
            'Specific question for grant discussion',
            placeholder='e.g., Is this activity consistent with approved NSP?'
        )
    
    # Generate brief
    st.divider()
    
    if st.button('Generate Brief', type='primary', use_container_width=True):
        if not case_id or not country:
            st.error('Case ID and Country are required')
        elif not activity_description or not target_population or not hiv_tb_outcome:
            st.error('Activity details (what, who, outcome) are required')
        else:
            # Create case object
            case = GC8ReprogrammingCase(
                case_id=case_id,
                country=country,
                activity_description=activity_description,
                target_population=target_population,
                hiv_tb_outcome=hiv_tb_outcome,
                what_was_proposed=what_was_proposed,
                what_changed=what_changed,
                change_source=change_source,
                change_evidence_label=change_evidence_label,
                grant_entry_point=grant_entry_point,
                grant_source_link=grant_source_link,
                grant_fit_to_check=grant_fit_to_check,
                cost_evidence_label=cost_evidence_label,
                next_decision=next_decision,
                who_needs_involved=who_needs_involved,
                specific_question=specific_question,
                prepared_by=prepared_by
            )
            
            # Add cost items
            for item_data in cost_items_data:
                if item_data['description']:
                    case.add_cost_item(**item_data)
            
            # Mark unverified details
            if not what_was_proposed or len(what_was_proposed.strip()) < 20:
                case.mark_unverified('What was proposed - needs more detail')
            
            if change_evidence_label == 'To be verified':
                case.mark_unverified('Change account - needs verification')
            
            if not grant_entry_point:
                case.mark_unverified('Grant entry point - not identified')
            
            if not cost_items_data or not all(item['quantity'] for item in cost_items_data):
                case.mark_unverified('Costs - pending country team input')
            
            # Generate brief text
            brief_text = format_reprogramming_brief(case)
            
            st.success('✓ Brief generated')
            
            # Display preview
            with st.expander('📄 Preview Brief', expanded=True):
                st.text_area('', brief_text, height=600, key='preview')
            
            # Download button
            filename = f"gc8_brief_{case_id}_{country.lower().replace(' ', '_')}.txt"
            st.download_button(
                'Download Brief',
                data=brief_text,
                file_name=filename,
                mime='text/plain',
                use_container_width=True
            )
            
            # Verification checklist
            st.subheader('Export Verification')
            st.caption('Check that labels and blank fields are preserved:')
            
            checklist = []
            checklist.append(('Evidence label present', f'[{change_evidence_label}]' in brief_text))
            checklist.append(('Cost evidence label present', f'[{cost_evidence_label}]' in brief_text))
            checklist.append(('Source cited', bool(change_source) and change_source in brief_text))
            checklist.append(('Unverified items flagged', '[TBD]' in brief_text or 'To be' in brief_text))
            checklist.append(('Grant source preserved', not grant_source_link or grant_source_link in brief_text))
            
            for check, passed in checklist:
                st.write(f"{'✓' if passed else '✗'} {check}")
    
    st.divider()
    st.caption('**Privacy**: This page accepts reviewer-approved cases only. Do not enter raw survey responses, emails, or personal data. Keep unverified details clearly labeled.')

elif page == 'Verified Evidence':
    st.header('Verified public financing evidence')
    st.success('This tab uses sourced published figures. Other tabs remain synthetic demonstrations.')
    verified = load('verified_observations')
    st.caption('Aggregate financial-report observations, NOT individual grants, and NOT BehaviorGPT predictions.')
    st.dataframe(verified[['institution','period','theme','metric','value','currency','unit','source_url','limitations']], hide_index=True, use_container_width=True)
    st.subheader('Wellcome: reported 2024 grant funding by programme')
    subset = verified[(verified.period == 2024) & (verified.metric == 'Grant funding')]
    st.bar_chart(subset.set_index('theme')['value'])
    st.caption('GBP millions. 2025 figures have different definitions and are excluded from this chart. These observations cannot support funder-level predictive validation.')
    st.markdown('**Source documents:** [Wellcome 2024 financial statements](https://wellcome.org/sites/default/files/2025-01/Wellcome-Trust-Annual-Report-And-Financial-Statements-2024.pdf) · [Wellcome 2025 financial statements](https://cms.wellcome.org/sites/default/files/2026-01/wellcome-trust-annual-report-and-financial-statements-2025.pdf)')
    st.info('Wellcome individual grant records are now available in Award-Level Explorer. They are separate from annual financial-report aggregates.')

elif page == 'Award-Level Explorer':
    st.header('Wellcome award-level explorer')
    st.caption('Browse the complete official Wellcome grants dataset (2000-2026) or upload your own export. No data sent to BehaviorGPT.')
    from wellcome_import import import_awards
    upload = st.file_uploader('Upload alternative Wellcome CSV or Excel export (optional)', type=['csv','xlsx','xls'])
    
    # Check for full analytical dataset first, fallback to legacy 600-row extract
    full_data = ROOT / 'wellcome_full_analytical.csv'
    legacy_data = ROOT / 'wellcome_awards_imported.csv'
    
    try:
        uploaded_data = False
        data_source = None
        
        if upload is not None:
            import tempfile
            with tempfile.NamedTemporaryFile(suffix=Path(upload.name).suffix,delete=False) as tmp:
                tmp.write(upload.getvalue()); tmp_path=Path(tmp.name)
            try: 
                awards=import_awards(tmp_path)
                uploaded_data=True
                data_source='uploaded'
            finally: tmp_path.unlink(missing_ok=True)
        elif full_data.exists():
            awards=pd.read_csv(full_data,parse_dates=['award_date'])
            data_source='full'
        elif legacy_data.exists():
            awards=pd.read_csv(legacy_data,parse_dates=['award_date'])
            data_source='legacy'
        else:
            awards=None
            data_source=None
        
        if awards is None:
            st.info('No award-level dataset available. Download the official Wellcome grants spreadsheet from https://wellcome.org/research-funding/funding-portfolio and upload it here.')
        else:
            if data_source == 'uploaded':
                st.success(f'✓ {len(awards):,} records loaded from your uploaded file.')
                st.warning('⚠️ UPLOADED DATA (not bundled dataset): Verify data provenance, completeness and currency independently before use. The global banner describes the bundled dataset, not this upload.')
            elif data_source == 'full':
                total_amount = awards['amount_gbp'].sum()
                st.success(f'✓ {len(awards):,} grants loaded from bundled official Wellcome dataset (£{total_amount:,.0f}, amount > £0)')
                st.info('📊 BUNDLED SOURCE: Official Wellcome grants awarded 1 October 2000 to 9 September 2026. Zero-amount records (studentships, institutional awards) excluded from analytical layer. See data/FULL_WELLCOME_IMPORT_AUDIT.md for reconciliation.')
            elif data_source == 'legacy':
                st.success(f'{len(awards):,} records loaded from bundled legacy demonstration extract.')
                st.error('⚠️ BUNDLED LEGACY DATA: This is a 600-row extract, NOT the full dataset. Upgrade by running: PYTHONPATH=./lib python import_full_wellcome.py')
            
            # Mental health candidates metric - count only actual keyword matches in displayed dataset
            # Load the candidate file to identify actual MH candidates (not all 'not_reviewed' records)
            mh_candidate_file = ROOT / 'wellcome_full_mh_candidates_unreviewed.csv'
            if mh_candidate_file.exists() and 'grant_id' in awards.columns:
                mh_candidates_df = pd.read_csv(mh_candidate_file)
                candidate_ids = set(mh_candidates_df['grant_id'])
                n = awards['grant_id'].isin(candidate_ids).sum()
                
                if n > 0 or data_source == 'full':
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric('Total grants', f'{len(awards):,}')
                    with col2:
                        st.metric('Mental health keyword candidates', f'{n:,}')
                    
                    if data_source == 'full':
                        st.caption(f'⚠️ {n:,} keyword candidates in analytical layer (amount > £0). Total candidates across all layers: 2,489 (includes 267 zero-amount). All require manual review. NOT verified mental health funding.')
                    else:
                        st.caption('⚠️ Keyword candidates require manual review. NOT verified mental health funding.')
            
            # Award activity by year
            if 'award_date' in awards.columns:
                awards['award_date']=pd.to_datetime(awards.award_date,errors='coerce')
                valid_dates = awards[awards.award_date.notna()]
                if len(valid_dates) > 0:
                    counts=valid_dates.groupby(valid_dates.award_date.dt.year).size().rename('Award count')
                    st.subheader('Award activity by calendar year')
                    st.bar_chart(counts)
            
            st.caption('Dataset is Wellcome only, not a global funding estimate. Keyword flagging is automated, not manually validated.')
            st.warning('Titles and amounts are official source records; mental health classifications have NOT been verified by domain experts.')
            
            # Search functionality
            term=st.text_input('Search titles and descriptions', 'mental health')
            if term:
                subset=awards[
                    awards['title'].fillna('').str.contains(term,case=False,regex=False) | 
                    awards['description'].fillna('').str.contains(term,case=False,regex=False)
                ]
            else:
                subset=awards
            
            st.metric('Matching records',len(subset))
            
            if len(subset) > 0:
                display_cols = ['grant_id','award_date','title','recipient','amount_gbp']
                if 'source_url' in subset.columns:
                    display_cols.append('source_url')
                st.dataframe(subset[display_cols].head(500),hide_index=True,use_container_width=True)
                st.download_button('Download matching records',subset.to_csv(index=False),'mindvest_wellcome_filtered.csv')
            
            st.caption('Search hits are not validated mental-health classifications. No summation across duplicates, supplements, or incompatible accounting periods is implied.')
    except Exception as e:
        st.error(f'Import could not be completed: {e}')
        import traceback
        with st.expander('Error details'):
            st.code(traceback.format_exc())

elif page == 'Mental Health Triage':
    st.header('Mental health grant triage — human review required')
    st.error('⚠️ DEMONSTRATION EXTRACT: Triage results based on 600-row extract only. Counts CANNOT be extrapolated to full dataset.')
    st.warning('All classifications below are automated keyword priorities, NOT verified grant classifications or evidence of investment amounts in mental health.')
    triage_file = ROOT / 'wellcome_mental_health_triage.csv'
    if not triage_file.exists():
        st.info('Run python build_triage.py to generate the local triage dataset.')
    else:
        t = pd.read_csv(triage_file, low_memory=False)
        st.metric('Records triaged', f'{len(t):,}')
        st.dataframe(t.groupby('triage_category').size().rename('record_count').reset_index(), hide_index=True, use_container_width=True)
        cat = st.selectbox('Review queue', sorted(t.triage_category.unique()))
        q = t[t.triage_category == cat]
        st.dataframe(q[['grant_id','title','recipient','award_date','triage_reason','source_url']].head(200), hide_index=True, use_container_width=True)
        st.download_button('Download review queue', q.to_csv(index=False), 'wellcome_review_queue.csv')
        st.caption('No funding totals are calculated from unreviewed categories. A manual audit is needed before interpreting thematic or geographic trends.')

elif page == 'Classification Validation':
    st.header('Human validation of mental health screening')
    st.error('⚠️ DEMONSTRATION EXTRACT: Sample drawn from 600-row extract only, NOT from full 26,288-record dataset. Results NOT representative.')
    st.warning('The sample is UNLABELLED. No grant has been manually verified. Do not treat screening flags as confirmed awards.')
    from validation import LABELS, audit_report
    sample_path = ROOT / 'wellcome_validation_sample.csv'
    sample = pd.read_csv(sample_path, keep_default_na=False)
    st.write('Stratified audit: 30 randomly selected grants per screening category (150 total), fixed seed for reproducibility.')
    st.dataframe(sample[['grant_id','triage_category','title','description','reviewer_label','adjudicated_label']],hide_index=True,use_container_width=True)
    st.download_button('Download blank reviewer worksheet',sample.to_csv(index=False),'wellcome_validation_sample.csv',mime='text/csv')
    st.markdown('Label each record **direct**, **integrated**, **not_mental_health**, or **uncertain**. Record reviewer ID and rationale; reconcile disagreements in `adjudicated_label`. Review descriptions and source links, not just keywords.')
    uploaded=st.file_uploader('Upload reviewed worksheet (CSV)',type=['csv'],key='reviewed_audit')
    if uploaded is not None:
        try:
            reviewed=pd.read_csv(uploaded,keep_default_na=False)
            # Validate schema
            required_cols = ['grant_id', 'triage_category', 'adjudicated_label']
            missing_cols = [col for col in required_cols if col not in reviewed.columns]
            if missing_cols:
                st.error(f'Uploaded file is missing required columns: {", ".join(missing_cols)}')
            elif set(reviewed.grant_id)!=set(sample.grant_id) or len(reviewed)!=len(sample):
                st.error('Uploaded IDs must match the full original audit sample exactly.')
            elif not reviewed.adjudicated_label.isin(LABELS+['']).all():
                st.error('Invalid adjudicated labels; use: '+', '.join(LABELS))
            else:
                population=pd.read_csv(ROOT/'wellcome_mental_health_triage.csv',usecols=['grant_id','triage_category'])
                report,estimate,complete=audit_report(reviewed,population)
                st.dataframe(report,hide_index=True,use_container_width=True)
                if complete:
                    st.metric('Stratified estimate of mental-health-relevant records',f'{estimate:,.0f}')
                    st.caption('Exploratory estimate, not a verified census or financial total. Requires uncertainty intervals, independent review, and source adjudication before publication.')
                else:
                    st.info('Audit incomplete or uncertain labels remain. No overall prevalence estimate is displayed.')
        except Exception as exc:
            st.error(f'Cannot process review file: {exc}')

elif page == 'Overview':
    a,b,c = st.columns(3)
    a.metric('Illustrative funders', len(funders))
    b.metric('Illustrative funding records', len(investments))
    c.metric('Candidate opportunities', len(opportunities))
    st.subheader('The three engines')
    st.markdown('**Discover** potential funders · **Analyze** historical choices · **Compare** financing needs with available resources')
    st.dataframe(opportunities[['name','theme','intervention']], hide_index=True, use_container_width=True)

elif page == 'Funder Discovery':
    st.header('Funder discovery')
    selected = st.selectbox('Select institution', funders.name)
    f = funders[funders.name == selected].iloc[0]
    st.write(f"**Mandate:** {f['mandate']}  |  **Type:** {f['type']}")
    history = investments[investments.funder_id == f.funder_id].sort_values('year')
    st.dataframe(history[['year','theme','country','amount','currency','instrument','finance_status']], hide_index=True, use_container_width=True)
    ranks = rank_opportunities(f.funder_id, funders, investments, opportunities, links)
    st.subheader('Candidate opportunities — transparent baseline')
    st.dataframe(ranks, hide_index=True, use_container_width=True)
    st.info('Baseline scores count matching historical themes; they are not probabilities or BehaviorGPT predictions. Funder type eligibility is only a coarse demonstration filter.')

elif page == 'Behavioral Intelligence':
    st.header('Behavioral intelligence')
    selected = st.selectbox('Institution', funders.name)
    fid = funders.loc[funders.name == selected,'funder_id'].iloc[0]
    hist = investments[investments.funder_id == fid].sort_values(['year','investment_id'])
    st.write('Observed sequence in the synthetic sample (not inferred searches or proposal reviews):')
    for _, record in hist.iterrows():
        st.write(f"**{record['year']}** · {record['theme']} · {record['instrument']} ({record['finance_status']})")
    st.bar_chart(hist.groupby('theme').size().rename('records'))
    st.caption('The bar chart counts records, not financial value. Different financing instruments are not summed.')

elif page == 'Capital Gaps':
    st.header('Capital gap explorer')
    st.caption('Hypothetical financing scenarios; not national funding estimates.')
    country = st.selectbox('Country', needs.country)
    r = needs[needs.country == country].iloc[0]
    gap = funding_gap(r.estimated_need_usd, r.available_financing_usd)
    a,b,c = st.columns(3)
    a.metric('Illustrative need (USD)', f"${r.estimated_need_usd:,.0f}")
    b.metric('Illustrative available financing (USD)', f"${r.available_financing_usd:,.0f}")
    c.metric('Illustrative gap (USD)', f"${gap:,.0f}" if gap is not None else 'Unknown')
    st.write('Intervention:',r.intervention)
    st.warning('A financing gap is only meaningful if need and available financing use matching years, geography, scope and accounting definitions. Missing data must not be interpreted as zero.')

elif page == 'Prospect Dossier':
    st.header('Prospect dossier')
    selected = st.selectbox('Funder', funders.name)
    f = funders[funders.name == selected].iloc[0]
    ranked = rank_opportunities(f.funder_id, funders, investments, opportunities, links)
    choice = st.selectbox('Opportunity', ranked.opportunity)
    r = ranked[ranked.opportunity == choice].iloc[0]
    st.markdown(f"### {selected} → {choice}")
    st.write('**Historical thematic overlap:**', r.matching_themes)
    st.write('**Illustrative eligibility by institution type:**', 'Matches' if r.eligible_type else 'Does not match')
    st.write('**Uncertainties:** institutional strategy, open calls, geographic eligibility, decision makers, budget, and current priorities require verification.')
    st.write('**Evidence status:** synthetic example; no external funding claim established.')
    st.download_button('Download brief', data=f'MindVest DEMO prospect brief\nFunder: {selected}\nOpportunity: {choice}\nThematic overlap: {r.matching_themes}\nEvidence: SYNTHETIC DEMO ONLY\n', file_name='mindvest_demo_brief.txt')

elif page == 'BehaviorGPT Readiness':
    st.header('BehaviorGPT integration readiness')
    st.write('The documented SDK can rank a catalog from ordered Search, View, and Order histories. We will experimentally treat confirmed awards as Order events, without inventing views or searches.')
    st.write('**Current state:** offline baseline only. No API key is read, no catalog is uploaded, and no external API is called.')
    st.write('**Next integration:** prepare the 15-column Parquet catalog; review mapping and data rights; explicitly approve upload; use `UnboxAIClient.complete` with the resulting `catalog_id`; evaluate against historical holdouts.')
    st.code('from behaviorgpt import UnboxAIClient, Order\n# After an approved catalog upload and with UNBOXAI_API_KEY in the environment:\n# client = UnboxAIClient(market="US")\n# result = client.complete([Order(["catalog_item_id"])], catalog_id="your_catalog_id", limit=5)', language='python')
    st.caption('Example is documentation-aligned scaffolding, not executed. Event IDs must correspond to items in the uploaded catalog.')
