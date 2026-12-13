# Advocacy Finder - Current Scope and Roadmap

## What This MVP Delivers (Session Build)

This initial build provides a **working prototype** of the advocacy funder finder with:

### Verified Data Coverage
- **4 curated precedents** from existing donor_brief.py:
  - Comic Relief Juntanza Fund (Colombia youth advocacy)
  - Comic Relief Bridging the Gaps (multi-country programme)
  - ICONIQ Co-Lab (Grassroot Soccer organizational funding)
  - EMpower South Africa portfolio

### Core Functionality
- Extract advocacy needs from campaign briefs
- Match on campaign activities (not just topics)
- Distinguish recommendations from related evidence
- Show current route status and next actions
- Export donor-ready briefs

### Example Briefs
- Philippines youth advocacy + municipal budget
- (Additional examples to be added with more research)

## What Requires Further Research

### Data Expansion Needed
To fully deliver on the product vision, the following research is required:

1. **Asia-Pacific Funder Mapping** (2-3 weeks)
   - AVPN member foundations
   - Open Society Foundations Asia
   - Asia Foundation
   - Australian Department of Foreign Affairs (DFAT)
   - Japanese International Cooperation Agency (JICA)
   - Korea Foundation
   - Regional foundations (India, Indonesia, Malaysia, Singapore, Thailand)

2. **Campaign Tracing** (3-4 weeks)
   - Identify successful advocacy campaigns in each target country
   - Trace back to funding sources via annual reports, acknowledgments
   - Verify award amounts and terms from public records
   - Contact grantees where public records insufficient

3. **Route Verification** (1-2 weeks per funder)
   - Review current official calls and deadlines
   - Verify eligibility criteria for each programme
   - Check consortium/fiscal sponsor requirements
   - Document application processes

4. **Multi-Country Research**
   - India: disability rights campaigns, youth participation
   - Indonesia: civic engagement, budget transparency
   - Thailand: youth organizing, mental health advocacy
   - Pacific Islands: community mobilization, climate + health
   - Each requires 1-2 weeks of focused research

## Why This Takes Time

**Verification standards**: Each precedent requires:
- Official source URL (funder announcement, annual report, or public registry)
- Confirmed award amount and date
- Clear description of what the award supported
- Current route status checked against official sources

**Example verification process**:
1. Find campaign mention in news/reports
2. Identify potential funder from campaign materials
3. Search funder website/annual reports for confirmation
4. Cross-reference multiple sources
5. Document what is established vs. assumed
6. Check if route is currently open

**Reality**: For comprehensive Asia-Pacific coverage, this means:
- 50-100 advocacy awards to verify
- 20-30 funders to research
- 500+ hours of research and verification

## Next Development Phases

### Phase 1: MVP (This Build)
- Working app with 4 verified precedents
- Core matching and export logic
- Framework for expansion

### Phase 2: Southeast Asia Expansion (3-4 weeks)
- Philippines: 10-15 verified awards
- Thailand: 8-12 verified awards
- Indonesia: 8-12 verified awards
- Vietnam, Malaysia: 5-8 verified awards each

### Phase 3: Broader Asia-Pacific (4-6 weeks)
- India: 15-20 verified awards
- Pacific Islands: 8-10 verified awards
- South Asia (Bangladesh, Nepal, Pakistan): 10-15 total

### Phase 4: Routes and Benchmarking (2-3 weeks)
- Current call verification for top 20 funders
- Benchmark against Candid/Grantable
- User testing and refinement

## How to Extend This MVP

To add new precedents to the system:

1. **Research and verify** the award using the standards above
2. **Add to advocacy_finder.py** VERIFIED_ADVOCACY_PRECEDENTS list
3. **Include fields**:
   - All basic precedent fields (funder, grantee, year, amount, etc.)
   - `activities_supported`: specific campaign activities funded
   - `advocacy_type`: stipends, coalition, mobilization, policy, etc.
   - `route_status`: open, closed, research_needed
   - `applicant_requirements`: who can apply
4. **Update tests** in test_advocacy_finder.py
5. **Document source** in VERIFIED_SOURCES.md

## Disclaimer

**This MVP demonstrates the concept with verified data**. The limited coverage (4 precedents, primarily mental health focus) means:
- Many legitimate advocacy funding sources are not yet included
- Geographic coverage is incomplete
- Some example briefs will show "no precedents found"
- This is accurate given current research scope, not a system failure

**To use this for real fundraising**: Expand the precedent database through systematic research as outlined above, or use this as a starting point and supplement with manual research.

## Value Delivered

Even with limited coverage, this MVP:
1. Demonstrates the matching approach (activities > topics)
2. Shows how to distinguish recommendations from context
3. Provides a working export format for donor briefs
4. Creates a framework that scales as more precedents are added
5. Makes coverage boundaries explicit and visible

The approach is sound. The data expansion is the work.
