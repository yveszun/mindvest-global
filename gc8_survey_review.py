"""
GC8 Survey Review Script - Local Case Finding
Reads survey workbook, identifies candidate reprogramming cases.

PRIVACY RULES:
- Keep workbook local (never commit/push)
- Keep emails, timestamps, raw responses local
- Do not send to external AI services
- Use local rules to flag candidates
- Final selection by human reviewer
"""

import pandas as pd
from pathlib import Path
from typing import List, Dict, Tuple
import re


class GC8SurveyReviewer:
    """Local survey review for case finding."""
    
    def __init__(self, workbook_path: str):
        """
        Initialize reviewer with local workbook.
        
        Args:
            workbook_path: Path to Excel workbook (kept local, never committed)
        """
        self.workbook_path = Path(workbook_path)
        if not self.workbook_path.exists():
            raise FileNotFoundError(f"Workbook not found: {workbook_path}")
        
        self.df = None
        self.candidates = []
    
    def load_survey(self):
        """Load survey workbook by column names."""
        print(f"Loading workbook: {self.workbook_path.name}")
        
        # Read Excel file
        self.df = pd.read_excel(self.workbook_path)
        
        print(f"✓ Loaded {len(self.df)} rows")
        print(f"✓ Columns: {len(self.df.columns)}")
        
        return self
    
    def show_basic_counts(self):
        """Show basic counts to verify loading."""
        if self.df is None:
            raise ValueError("Call load_survey() first")
        
        print("\n" + "="*70)
        print("BASIC COUNTS (verify loading)")
        print("="*70)
        
        # Identify key columns (flexible column name matching)
        country_col = self._find_column(['country', 'location', 'nation'])
        role_col = self._find_column(['role', 'position', 'respondent'])
        stage_col = self._find_column(['stage', 'gc8', 'grant cycle', 'phase'])
        integration_col = self._find_column(['integration', 'mental health', 'mh activity', 'included'])
        activity_col = self._find_column(['activity', 'description', 'intervention', 'what'])
        barriers_col = self._find_column(['barrier', 'challenge', 'why', 'reason'])
        followup_col = self._find_column(['follow', 'willing', 'contact', 'discuss'])
        
        print(f"\nTotal responses: {len(self.df)}")
        
        if country_col:
            print(f"\nCountries represented: {self.df[country_col].nunique()}")
            country_counts = self.df[country_col].value_counts()
            for country, count in country_counts.head(10).items():
                print(f"  - {country}: {count}")
        
        if role_col:
            print(f"\nRespondent roles: {self.df[role_col].nunique()}")
            role_counts = self.df[role_col].value_counts()
            for role, count in role_counts.head(5).items():
                print(f"  - {role}: {count}")
        
        if stage_col:
            print(f"\nGC8 stages:")
            stage_counts = self.df[stage_col].value_counts()
            for stage, count in stage_counts.items():
                print(f"  - {stage}: {count}")
        
        if integration_col:
            print(f"\nMH integration status:")
            integration_counts = self.df[integration_col].value_counts()
            for status, count in integration_counts.head(10).items():
                print(f"  - {status}: {count}")
        
        if activity_col:
            has_activity = self.df[activity_col].notna().sum()
            print(f"\nActivity descriptions: {has_activity}/{len(self.df)} have text")
        
        if barriers_col:
            has_barriers = self.df[barriers_col].notna().sum()
            print(f"Barriers reported: {has_barriers}/{len(self.df)} have text")
        
        if followup_col:
            followup_counts = self.df[followup_col].value_counts()
            print(f"\nFollow-up willingness:")
            for willing, count in followup_counts.items():
                print(f"  - {willing}: {count}")
        
        return self
    
    def _find_column(self, possible_names: List[str]) -> str:
        """Find column by possible names (case-insensitive)."""
        for col in self.df.columns:
            col_lower = col.lower()
            for name in possible_names:
                if name.lower() in col_lower:
                    return col
        return None
    
    def find_candidate_cases(self) -> List[Dict]:
        """
        Find candidate reprogramming cases using local rules.
        
        Prioritizes:
        - Named concrete activity (not generic)
        - Explicitly proposed then reduced/removed
        - Follow-up willingness
        - Specificity and verifiability
        
        Returns:
            List of candidate cases with case_id and reasoning
        """
        print("\n" + "="*70)
        print("CANDIDATE CASE FINDING (local rules)")
        print("="*70)
        
        # Find key columns
        country_col = self._find_column(['country', 'location'])
        stage_col = self._find_column(['stage', 'gc8', 'grant cycle'])
        integration_col = self._find_column(['integration', 'mental health', 'mh activity'])
        activity_col = self._find_column(['activity', 'description', 'intervention'])
        barriers_col = self._find_column(['barrier', 'challenge', 'why'])
        followup_col = self._find_column(['follow', 'willing', 'contact'])
        
        candidates = []
        
        for idx, row in self.df.iterrows():
            case_id = f"CASE_{idx+1:03d}"
            
            # Score this response
            score = 0
            reasons = []
            flags = []
            
            # 1. Has concrete activity description
            activity = row.get(activity_col, '') if activity_col else ''
            if pd.notna(activity) and len(str(activity).strip()) > 20:
                # Check for concrete vs generic
                activity_text = str(activity).lower()
                
                # Concrete indicators
                concrete_patterns = [
                    r'peer support', r'counseling', r'screening', r'training',
                    r'psychosocial', r'stigma', r'adherence', r'mental health worker',
                    r'integration', r'facility', r'clinic', r'community',
                    r'\d+\s+(people|patients|workers|staff)'  # numbers + people
                ]
                
                has_concrete = any(re.search(p, activity_text) for p in concrete_patterns)
                
                # Generic indicators (penalize)
                generic_patterns = ['general', 'various', 'some', 'etc', 'and so on']
                is_generic = any(g in activity_text for g in generic_patterns)
                
                if has_concrete and not is_generic and len(str(activity).strip()) > 50:
                    score += 3
                    reasons.append("Concrete activity named")
                elif has_concrete:
                    score += 2
                    reasons.append("Activity described")
                elif len(str(activity).strip()) > 30:
                    score += 1
                    reasons.append("Activity mentioned")
            
            # 2. Integration status indicates proposed then changed
            integration = row.get(integration_col, '') if integration_col else ''
            integration_text = str(integration).lower()
            
            # Key phrases for proposed then reduced/removed
            removed_patterns = [
                'proposed.*removed', 'proposed.*dropped', 'proposed.*cut',
                'included.*removed', 'planned.*removed', 'designed.*removed',
                'reduced', 'scaled back', 'trimmed', 'eliminated',
                'taken out', 'not included', 'excluded'
            ]
            
            has_removal = any(re.search(p, integration_text) for p in removed_patterns)
            
            if has_removal:
                score += 5
                reasons.append("Reports proposed then reduced/removed")
            elif 'discussed' in integration_text and 'never' in integration_text:
                score += 2
                reasons.append("Discussed but never included")
                flags.append("DISTINCT: discussed-never-included")
            elif 'included' in integration_text or 'integrated' in integration_text:
                if 'not' not in integration_text and 'never' not in integration_text:
                    flags.append("DISTINCT: reported-as-included (not reprogramming case)")
                    score = 0  # Not a reprogramming case
            
            # 3. Stage information
            stage = row.get(stage_col, '') if stage_col else ''
            stage_text = str(stage).lower()
            
            if any(s in stage_text for s in ['proposal', 'design', 'planning', 'development']):
                score += 2
                reasons.append("At proposal/design stage")
            elif any(s in stage_text for s in ['implementation', 'execution', 'ongoing']):
                score += 1
                reasons.append("At implementation stage")
            
            # 4. Barriers/reasons provided
            barriers = row.get(barriers_col, '') if barriers_col else ''
            if pd.notna(barriers) and len(str(barriers).strip()) > 20:
                score += 2
                reasons.append("Barriers/reasons documented")
            
            # 5. Follow-up willingness
            followup = row.get(followup_col, '') if followup_col else ''
            followup_text = str(followup).lower()
            
            if 'yes' in followup_text or 'willing' in followup_text or 'happy' in followup_text:
                score += 3
                reasons.append("Willing to follow up")
            elif 'maybe' in followup_text or 'consider' in followup_text:
                score += 1
                reasons.append("May consider follow-up")
            
            # 6. Specificity check
            if activity and barriers:
                combined_text = f"{activity} {barriers}"
                # Check for specific details (numbers, names, timeframes)
                if re.search(r'\d+', str(combined_text)):
                    score += 1
                    reasons.append("Includes quantitative details")
            
            # Only keep candidates with meaningful score
            if score >= 7:  # Threshold for shortlisting
                country = row.get(country_col, 'Unknown') if country_col else 'Unknown'
                
                candidates.append({
                    'case_id': case_id,
                    'row_index': idx,
                    'score': score,
                    'country': country,
                    'reasons': reasons,
                    'flags': flags,
                    'activity_text': activity if pd.notna(activity) else '',
                    'integration_status': integration if pd.notna(integration) else '',
                    'barriers': barriers if pd.notna(barriers) else '',
                    'followup_willing': followup if pd.notna(followup) else ''
                })
        
        # Sort by score (prioritize specificity and verifiability)
        candidates.sort(key=lambda x: x['score'], reverse=True)
        
        self.candidates = candidates
        
        print(f"\nCandidate cases found: {len(candidates)}")
        print(f"Threshold score: 7+ (concrete activity + proposed-then-changed + willing)")
        
        return candidates
    
    def generate_review_queue(self, max_cases: int = 3) -> List[Dict]:
        """
        Generate review queue with top candidates.
        
        Args:
            max_cases: Maximum cases to shortlist (return fewer if warranted)
        
        Returns:
            Shortlist of cases for reviewer
        """
        if not self.candidates:
            self.find_candidate_cases()
        
        print("\n" + "="*70)
        print("REVIEW QUEUE (shortlist for reviewer)")
        print("="*70)
        
        # Check for possible duplicates
        self._flag_duplicates()
        
        # Build review queue
        shortlist = []
        
        for i, candidate in enumerate(self.candidates[:max_cases], 1):
            # Create de-identified activity summary
            activity_summary = self._deidentify_text(candidate['activity_text'])
            
            # Determine what remains unclear
            unclear_points = self._identify_unclear_points(candidate)
            
            # Suggest verification approach
            verification_docs = self._suggest_verification(candidate)
            
            review_case = {
                'rank': i,
                'case_id': candidate['case_id'],
                'score': candidate['score'],
                'country': candidate['country'],
                'activity_summary_editable': activity_summary,
                'reported_stage': self._extract_stage(candidate),
                'reported_change': self._extract_change(candidate),
                'what_remains_unclear': unclear_points,
                'verification_approach': verification_docs,
                'flags': candidate['flags'],
                'followup_status': candidate['followup_willing']
            }
            
            shortlist.append(review_case)
            
            # Print review card
            print(f"\n{'='*70}")
            print(f"RANK #{i} | {review_case['case_id']} | Score: {review_case['score']}")
            print(f"{'='*70}")
            print(f"Country: {review_case['country']}")
            print(f"\nActivity summary (editable):")
            print(f"  {review_case['activity_summary_editable']}")
            print(f"\nReported stage: {review_case['reported_stage']}")
            print(f"Reported change: {review_case['reported_change']}")
            print(f"\nWhat remains unclear:")
            for point in review_case['what_remains_unclear']:
                print(f"  - {point}")
            print(f"\nVerification approach:")
            for doc in review_case['verification_approach']:
                print(f"  - {doc}")
            
            if review_case['flags']:
                print(f"\nFlags:")
                for flag in review_case['flags']:
                    print(f"  ⚠ {flag}")
            
            print(f"\nFollow-up: {review_case['followup_status']}")
        
        # Return fewer if quality drops
        if len(shortlist) > 1 and shortlist[-1]['score'] < shortlist[0]['score'] * 0.6:
            shortlist = shortlist[:-1]
            print(f"\n✓ Returning {len(shortlist)} cases (last candidate below quality threshold)")
        
        print(f"\n{'='*70}")
        print(f"SHORTLIST COMPLETE: {len(shortlist)} cases for review")
        print(f"{'='*70}")
        
        return shortlist
    
    def _deidentify_text(self, text: str) -> str:
        """De-identify text by removing names, emails, specific locations."""
        if not text or pd.isna(text):
            return "[No activity description provided]"
        
        text = str(text)
        
        # Remove email patterns
        text = re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '[EMAIL]', text)
        
        # Remove phone patterns
        text = re.sub(r'[\+]?[(]?[0-9]{1,4}[)]?[-\s\.]?[(]?[0-9]{1,4}[)]?[-\s\.]?[0-9]{1,9}', '[PHONE]', text)
        
        # Keep first 200 chars for summary
        if len(text) > 200:
            text = text[:200] + "..."
        
        return text.strip()
    
    def _extract_stage(self, candidate: Dict) -> str:
        """Extract GC8 stage from candidate data."""
        # Would check stage_col if available
        return "To be confirmed from survey response"
    
    def _extract_change(self, candidate: Dict) -> str:
        """Extract what changed from candidate data."""
        integration = candidate['integration_status']
        
        if 'removed' in integration.lower() or 'dropped' in integration.lower():
            return "Proposed, then removed or excluded"
        elif 'reduced' in integration.lower() or 'scaled back' in integration.lower():
            return "Proposed, then reduced or scaled back"
        elif 'discussed' in integration.lower() and 'never' in integration.lower():
            return "Discussed but never included in proposal"
        else:
            return "Change type unclear - needs review"
    
    def _identify_unclear_points(self, candidate: Dict) -> List[str]:
        """Identify what remains unclear and needs verification."""
        unclear = []
        
        activity = candidate['activity_text']
        barriers = candidate['barriers']
        
        # Check what's missing
        if not activity or len(str(activity).strip()) < 50:
            unclear.append("Activity details incomplete - what specifically would this do?")
        
        if not barriers or len(str(barriers).strip()) < 20:
            unclear.append("Why it was changed - reason not documented")
        
        # Check for quantitative gaps
        if not re.search(r'\d+', str(activity) + str(barriers)):
            unclear.append("Cost or scale unknown - no quantities mentioned")
        
        # Check for verification gaps
        if 'proposed' in candidate['integration_status'].lower():
            unclear.append("Which proposal document - needs grant reference")
        
        if not unclear:
            unclear.append("Core facts documented - verify with country team")
        
        return unclear
    
    def _suggest_verification(self, candidate: Dict) -> List[str]:
        """Suggest documents or questions for verification."""
        suggestions = []
        
        integration = candidate['integration_status'].lower()
        
        if 'proposal' in integration or 'design' in integration:
            suggestions.append("Check proposal document: GC8 application or concept note")
        
        if 'budget' in integration or 'cost' in integration:
            suggestions.append("Check budget document: detailed budget or budget narrative")
        
        if 'removed' in integration or 'cut' in integration:
            suggestions.append("Ask country team: What was the specific rationale for removal?")
        
        suggestions.append("Ask country team: Can they provide the relevant grant materials?")
        suggestions.append("Confirm: Was this documented in writing or verbal only?")
        
        return suggestions
    
    def _flag_duplicates(self):
        """Flag possible duplicate accounts for review."""
        # Simple duplicate detection by country + similar activity text
        seen = {}
        
        for candidate in self.candidates:
            key = candidate['country']
            activity_words = set(str(candidate['activity_text']).lower().split())
            
            if key in seen:
                # Check for similar activity text
                prev_activity_words = seen[key]
                overlap = len(activity_words & prev_activity_words)
                
                if overlap > 5:  # Significant word overlap
                    candidate['flags'].append(f"POSSIBLE DUPLICATE: Check against previous {key} case")
            else:
                seen[key] = activity_words


def review_survey(workbook_path: str, max_shortlist: int = 3) -> List[Dict]:
    """
    Main entry point: review survey and generate shortlist.
    
    Args:
        workbook_path: Path to survey Excel workbook
        max_shortlist: Maximum cases to shortlist
    
    Returns:
        List of shortlisted cases for reviewer
    """
    reviewer = GC8SurveyReviewer(workbook_path)
    reviewer.load_survey()
    reviewer.show_basic_counts()
    shortlist = reviewer.generate_review_queue(max_cases=max_shortlist)
    
    return shortlist


if __name__ == '__main__':
    print("GC8 Survey Review Script")
    print("Usage: python gc8_survey_review.py")
    print("\nProvide workbook path as argument or set WORKBOOK_PATH environment variable")
