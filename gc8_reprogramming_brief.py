"""
GC8 Reprogramming Brief Generator
Creates one-page briefs for reintroducing cut mental health activities.
"""

from typing import Dict, List, Optional
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class CostItem:
    """Single cost line item."""
    description: str
    quantity: Optional[float] = None
    unit: Optional[str] = None
    unit_cost: Optional[float] = None
    currency: Optional[str] = None
    total: Optional[float] = None
    source: str = "To be provided by country team"
    
    def is_complete(self) -> bool:
        """Check if cost item has all required fields."""
        return all([
            self.quantity is not None,
            self.unit,
            self.unit_cost is not None,
            self.currency,
            self.total is not None
        ])


@dataclass
class GC8ReprogrammingCase:
    """Complete reprogramming case with evidence labels."""
    
    # Case identification
    case_id: str
    country: str
    
    # Activity details
    activity_description: str  # What it would do
    target_population: str  # Who it would serve
    hiv_tb_outcome: str  # HIV/TB outcome it aims to support
    
    # What changed
    what_was_proposed: str
    what_changed: str  # What happened (reduced/removed/never included)
    change_source: str  # Where this account came from
    change_evidence_label: str = "Reported in survey"  # or "Confirmed by country team" or "Documented in grant materials"
    
    # Grant entry point
    grant_entry_point: str = ""  # e.g., "GC8 Additional Investment Request"
    grant_source_link: str = ""
    grant_fit_to_check: str = "To be verified: eligibility and submission window"
    
    # Costs
    cost_items: List[CostItem] = field(default_factory=list)
    cost_evidence_label: str = "To be provided by country team"
    
    # Next steps
    next_decision: str = ""
    who_needs_involved: str = ""
    specific_question: str = ""
    
    # Metadata
    prepared_by: str = "MindVest GC8 workflow"
    prepared_date: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d"))
    
    # Evidence tracking
    unverified_details: List[str] = field(default_factory=list)
    verified_details: List[str] = field(default_factory=list)
    
    def add_cost_item(self, description: str, **kwargs) -> CostItem:
        """Add a cost item to the case."""
        item = CostItem(description=description, **kwargs)
        self.cost_items.append(item)
        return item
    
    def mark_verified(self, detail: str):
        """Mark a detail as verified."""
        if detail in self.unverified_details:
            self.unverified_details.remove(detail)
        if detail not in self.verified_details:
            self.verified_details.append(detail)
    
    def mark_unverified(self, detail: str):
        """Mark a detail as needing verification."""
        if detail not in self.unverified_details:
            self.unverified_details.append(detail)
    
    def get_total_cost(self) -> Optional[float]:
        """Calculate total cost if all items complete."""
        if not self.cost_items:
            return None
        
        if all(item.is_complete() for item in self.cost_items):
            return sum(item.total for item in self.cost_items)
        
        return None


def format_reprogramming_brief(case: GC8ReprogrammingCase) -> str:
    """
    Format one-page reprogramming brief with evidence labels.
    
    Args:
        case: GC8ReprogrammingCase with all details
    
    Returns:
        Formatted one-page brief text
    """
    lines = []
    
    # Header
    lines.append("="*80)
    lines.append("GC8 MENTAL HEALTH ACTIVITY REPROGRAMMING BRIEF")
    lines.append("="*80)
    lines.append("")
    lines.append(f"Case ID: {case.case_id}")
    lines.append(f"Country: {case.country}")
    lines.append(f"Prepared: {case.prepared_date} by {case.prepared_by}")
    lines.append("")
    
    # Activity overview
    lines.append("-"*80)
    lines.append("WHAT THIS ACTIVITY WOULD DO")
    lines.append("-"*80)
    lines.append(case.activity_description)
    lines.append("")
    lines.append(f"Target population: {case.target_population}")
    lines.append(f"HIV/TB outcome supported: {case.hiv_tb_outcome}")
    lines.append("")
    
    # What changed
    lines.append("-"*80)
    lines.append("WHAT HAPPENED")
    lines.append("-"*80)
    lines.append(f"What was proposed: {case.what_was_proposed}")
    lines.append(f"What changed: {case.what_changed}")
    lines.append("")
    lines.append(f"Source: {case.change_source}")
    lines.append(f"Evidence: [{case.change_evidence_label}]")
    lines.append("")
    
    # Grant entry point
    lines.append("-"*80)
    lines.append("CANDIDATE GRANT ENTRY POINT")
    lines.append("-"*80)
    
    if case.grant_entry_point:
        lines.append(f"Route: {case.grant_entry_point}")
        
        if case.grant_source_link:
            lines.append(f"Source: {case.grant_source_link}")
        
        lines.append(f"To check: {case.grant_fit_to_check}")
    else:
        lines.append("[No grant entry point identified yet]")
        lines.append("To identify: Research available GC8 mechanisms and windows")
    
    lines.append("")
    
    # Costs
    lines.append("-"*80)
    lines.append("ESTIMATED COSTS")
    lines.append("-"*80)
    
    if case.cost_items:
        # Table header
        lines.append(f"{'Item':<40} {'Qty':<8} {'Unit':<12} {'Unit Cost':<15} {'Total':<15}")
        lines.append("-"*80)
        
        for item in case.cost_items:
            qty_str = f"{item.quantity:,.0f}" if item.quantity else "[TBD]"
            unit_str = item.unit if item.unit else "[TBD]"
            
            if item.unit_cost and item.currency:
                unit_cost_str = f"{item.currency} {item.unit_cost:,.2f}"
            else:
                unit_cost_str = "[TBD]"
            
            if item.total and item.currency:
                total_str = f"{item.currency} {item.total:,.2f}"
            else:
                total_str = "[TBD]"
            
            lines.append(f"{item.description[:39]:<40} {qty_str:<8} {unit_str:<12} {unit_cost_str:<15} {total_str:<15}")
        
        lines.append("-"*80)
        
        total = case.get_total_cost()
        if total and case.cost_items[0].currency:
            lines.append(f"{'TOTAL':<40} {'':<8} {'':<12} {'':<15} {case.cost_items[0].currency} {total:,.2f}")
        else:
            lines.append(f"{'TOTAL':<40} {'':<8} {'':<12} {'':<15} [Pending country team input]")
        
        lines.append("")
        lines.append(f"Cost evidence: [{case.cost_evidence_label}]")
    else:
        lines.append("[No cost items entered yet]")
        lines.append("To complete: Request detailed budget from country team")
    
    lines.append("")
    
    # Next steps
    lines.append("-"*80)
    lines.append("NEXT STEPS")
    lines.append("-"*80)
    
    if case.next_decision:
        lines.append(f"Decision needed: {case.next_decision}")
    else:
        lines.append("Decision needed: [To be determined]")
    
    if case.who_needs_involved:
        lines.append(f"Who to involve: {case.who_needs_involved}")
    else:
        lines.append("Who to involve: [To be determined]")
    
    if case.specific_question:
        lines.append(f"Question for grant discussion: {case.specific_question}")
    else:
        lines.append("Question for grant discussion: [To be determined]")
    
    lines.append("")
    
    # Evidence summary
    lines.append("-"*80)
    lines.append("EVIDENCE STATUS")
    lines.append("-"*80)
    
    if case.verified_details:
        lines.append("Verified:")
        for detail in case.verified_details:
            lines.append(f"  ✓ {detail}")
        lines.append("")
    
    if case.unverified_details:
        lines.append("Needs verification:")
        for detail in case.unverified_details:
            lines.append(f"  ⚠ {detail}")
        lines.append("")
    
    # Footer
    lines.append("="*80)
    lines.append("END OF BRIEF")
    lines.append("")
    lines.append("Evidence labels used:")
    lines.append("  [Reported in survey] = From GC8 survey response")
    lines.append("  [Confirmed by country team] = Country team has verified")
    lines.append("  [Documented in grant materials] = Found in proposal/budget documents")
    lines.append("  [To be provided] = Information not yet available")
    lines.append("="*80)
    
    return '\n'.join(lines)


def create_example_case() -> GC8ReprogrammingCase:
    """
    Create a placeholder example case structure.
    DO NOT populate with real data until reviewer approves a case for sharing.
    """
    case = GC8ReprogrammingCase(
        case_id="EXAMPLE_001",
        country="[Country name]",
        activity_description="[Describe what the activity would do - e.g., integrate mental health screening into TB clinics]",
        target_population="[Who would be served - e.g., TB patients with depression symptoms]",
        hiv_tb_outcome="[HIV/TB outcome - e.g., improve TB treatment adherence]",
        what_was_proposed="[What was in the original proposal]",
        what_changed="[What happened - proposed then removed/reduced/never included]",
        change_source="[Where this account came from - e.g., Survey response from Country Coordinator]",
        change_evidence_label="[Evidence label - Reported in survey/Confirmed/Documented]"
    )
    
    # Add blank cost template
    case.add_cost_item(
        description="[Cost item description]",
        quantity=None,
        unit="[unit]",
        unit_cost=None,
        currency="USD",
        total=None
    )
    
    # Mark what needs verification
    case.mark_unverified("Activity details and target population")
    case.mark_unverified("Costs and budget breakdown")
    case.mark_unverified("Grant entry point eligibility")
    
    return case


if __name__ == '__main__':
    # Example usage
    example = create_example_case()
    brief_text = format_reprogramming_brief(example)
    print(brief_text)
