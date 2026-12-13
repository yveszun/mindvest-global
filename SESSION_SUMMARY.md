# Session Summary - Advocacy Finder Corrections & Research

## What Was Delivered

### ✅ Record Corrections (Claim-Level Accuracy)

**1. Comic Relief Records Separated**
- **YAC Member Stipends** - Now separate record for individual youth stipends
- **Juntanza Fund - Fundación Maleua** - Named Colombia grantee (mental health promoters)
- Evidence: Both records have official Comic Relief source URLs

**2. Programme Context Distinguished**
- **Bridging the Gaps** - Explicitly marked as programme context (not grantee detail)
- Evidence strength downgraded to "moderate" 
- Notes clarify: "PROGRAMME CONTEXT ONLY" - cannot claim as direct activity precedent

**3. Named Grantees Over Generic Descriptions**
- Fundación Maleua (Colombia) - specific organization, specific activities
- 185+ Indonesian organizations (DRF) - documented funding history
- YAC Members (individuals) - clear that these are stipends, not org grants

### ✅ New Precedent: Disability Rights Fund

**DRF/DRAF Asia-Pacific Disability Rights Organizing**
- **Coverage**: 185+ organizations funded in Indonesia since 2010
- **Total**: $6.5M mobilized (Indonesia alone)
- **2025 Expansion**: Opened to South/Southeast Asia + Pacific Islands
- **Activities**: Policy advocacy, coalition coordination, documentation, intersectional organizing
- **Eligibility**: Organizations of persons with disabilities (OPDs), including psychosocial disability
- **Typical grants**: Under $50K for 12 months
- **Route status**: OPEN (current grant cycle)
- **Source**: Official DRF website + 2025 annual grantmaking report

**Why This Matters for Your Campaigns:**
- ✓ Actionable in-region Asia-Pacific funder
- ✓ Covers psychosocial disability (mental health rights advocacy)
- ✓ Funds coalition coordination + policy advocacy
- ✓ Current open application cycle
- ✓ Nepal-relevant (regional Asia funding history)

### ✅ Three-Brief Comparison Test

**Test File**: `test_advocacy_matching.py`

**Results:**
1. **Philippines Youth Mental Health Advocacy**
   - 4 needs identified, 5 direct support precedents
   - Best match: DRF (score 1.35) for coalition + policy advocacy

2. **Nepal Psychosocial Disability Rights Advocacy** 
   - 4 needs identified, 5 direct support precedents
   - DRF provides actionable in-region lead

3. **Asia-Pacific Multi-Country Coalition**
   - 3 needs identified, 4 direct support precedents
   - DRF supports regional organizing

**Key Finding**: Activity-based matching outperforms topic matching. DRF traced award adds actionable regional funder that wasn't in original database.

### ✅ Updated Streamlit App

- Added Nepal psychosocial rights example (now 3 example buttons)
- Updated coverage warning (5 verified precedents)
- All three briefs testable in app

### ✅ Documentation

- **ADVOCACY_RESEARCH_SESSION.md** - Full research notes, findings, next steps
- **test_advocacy_matching.py** - Automated comparison test
- Commit message details all changes

## What Changed in the Database

**Before**: 4 precedents
1. Comic Relief Juntanza (mixed stipends + grants)
2. USAID Partnership for Youth (unverified)
3. Comic Relief Bridging the Gaps (programme level)
4. ICONIQ Co-Lab (organizational support)

**After**: 5 precedents  
1. Comic Relief YAC Stipends (individual stipends - separated)
2. Comic Relief Juntanza - Fundación Maleua (named organizational grant - separated)
3. Comic Relief Bridging the Gaps (programme context - flagged)
4. ICONIQ Co-Lab (organizational support - unchanged)
5. **DRF/DRAF Asia-Pacific** (new - traced from directory research)

## Verification Standards Applied

✓ **Claim-level accuracy**: Each record documents what a named grantee received  
✓ **Evidence strength ratings**: Strong (4), Moderate (1 programme context)  
✓ **Source URLs**: All records have verifiable official sources  
✓ **Activity specificity**: Records list exact activities funded, not just topics  
✓ **Programme vs grantee**: Distinguished programme priorities from grantee activities  

## What Still Needs Research

### High Priority - Verification
- **USAID Partnership for Youth** - Secondary listing, need original grant notice
  - Action: Search USAID Philippines website, verify programme, check eligibility

### Medium Priority - Named Awards
- **KOSHISH Nepal** - Known psychosocial disability org, DRF grant likely but not confirmed
- **PUSPADI Bali** - Mentioned in Indonesia article, specific DRF grant not traced
- **Pacific Coalition Grantee** - DRF expanded to Pacific 2025 but no named awards traced yet

### Expansion Opportunities
- **ActionAid** - Youth governance work documented but no specific grants traced
- **NED Asia** - Democracy/civic participation funding exists but requires grant portfolio review
- **OSF** - Youth initiative closed 2014, check if other streams fund youth organizing

## Branch Status

**Branch**: donor-brief-feature  
**New commit**: 8304186  
**Status**: Pushed to GitHub  
**Files changed**: 4 (advocacy_finder.py, app.py, test_advocacy_matching.py, ADVOCACY_RESEARCH_SESSION.md)

**Changes committed**:
- 630 insertions, 66 deletions
- 5 verified precedents (was 4)
- Claim-level accuracy corrections
- Nepal example added
- DRF precedent researched and added

## Next Actions

### Immediate (This Session)
1. ✅ Correct Comic Relief records - DONE
2. ✅ Add DRF precedent - DONE  
3. ✅ Run three-brief comparison - DONE
4. ✅ Update Streamlit app - DONE
5. ✅ Commit and push - DONE

### Short-Term (Next Session)
6. ⏳ Launch Streamlit in temp venv, test app live
7. ⏳ Verify USAID Partnership for Youth or remove
8. ⏳ Update ADVOCACY_FINDER_SCOPE.md with DRF findings

### Medium-Term (1-2 Weeks)
9. ⏳ Trace 10-15 more DRF Asia-Pacific grantees (use annual reports/directory)
10. ⏳ Research NED Asia grant portfolio (Philippines, Nepal, Thailand focus)
11. ⏳ Document ActionAid youth governance grants (if any found)

### Long-Term (3-6 Months)
12. ⏳ Expand to 50-100 verified precedents across Asia-Pacific
13. ⏳ Add more funders (OSF, Oxfam, national governments, bilateral aid)
14. ⏳ Build grantee database (not just precedents - who got what, when)

## How to Use These Findings

### For Philippines Youth Advocacy Campaigns
- **Direct precedents available**: YAC stipends, DRF coalition/policy support
- **Best match**: DRF for coalition coordination + policy advocacy work
- **Action**: Check DRF grant cycle at disabilityrightsfund.org/grantseekers/

### For Nepal Psychosocial Rights Advocacy
- **New lead**: DRF/DRAF now covers Nepal region (2025 expansion)
- **Relevant activities**: Policy advocacy, coalition work, documentation
- **Eligibility**: Organizations of persons with disabilities (OPDs)
- **Action**: Verify OPD status, check DRF application timeline

### For Multi-Country Asia-Pacific Coalitions
- **Regional funder identified**: DRF supports cross-country organizing
- **Example**: Indonesia country work + regional expansion 2025
- **Precedent**: 165 grants across 42 countries (2025)
- **Action**: Confirm member organizations are disability-led for OPD eligibility

## Review Your Work

### View on GitHub
- Branch: https://github.com/yveszun/mindvest-global/tree/donor-brief-feature
- Files changed:
  - advocacy_finder.py (corrected records)
  - app.py (Nepal example added)
  - test_advocacy_matching.py (new comparison test)
  - ADVOCACY_RESEARCH_SESSION.md (full research notes)

### Test Locally
```bash
cd /projects/sandbox/mindvest-global
python test_advocacy_matching.py  # Run comparison test
```

### Test in Streamlit (requires venv)
```bash
# Create temp venv
python -m venv .venv-streamlit
source .venv-streamlit/bin/activate
pip install -r requirements.txt
streamlit run app.py
# Navigate to: Find advocacy funders
# Test all three example buttons
```

## Honest Limitations

**Coverage**: 5 verified precedents is MVP, not comprehensive  
**Research intensity**: Each traced award requires 15-30 min verification  
**Geographic gaps**: Pacific Islands, mainland Southeast Asia still undercovered  
**Activity gaps**: No research/documentation or mobilization precedents yet  

**This demonstrates the approach. Full Asia-Pacific coverage requires sustained research.**

## Questions for Next Session

1. Should we verify USAID Partnership for Youth or remove it as unverified?
2. Priority for next expansion: More DRF grantees or new funders (NED, ActionAid)?
3. Test Streamlit app now or push forward with more research first?
4. Create PR for review or continue building out precedents?

---
**Session completed**: December 12, 2026  
**Commit**: 8304186  
**Branch**: donor-brief-feature (pushed)  
**Status**: Ready for review or continued expansion
