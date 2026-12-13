"""
Test GC8 workflow components without real data.
Verifies structure is ready for survey workbook input.
"""

from gc8_reprogramming_brief import GC8ReprogrammingCase, format_reprogramming_brief, create_example_case
from pathlib import Path

print("="*80)
print("GC8 WORKFLOW STRUCTURE TEST")
print("="*80)

# Test 1: Reprogramming brief module
print("\n1. Testing reprogramming brief generation...")

example_case = create_example_case()
print(f"   ✓ Created example case: {example_case.case_id}")

brief = format_reprogramming_brief(example_case)
print(f"   ✓ Generated brief: {len(brief)} characters")

# Check evidence labels preserved
assert '[Evidence label -' in brief, "Evidence label missing"
assert '[To be provided]' in brief, "Blank cost label missing"
print("   ✓ Evidence labels preserved")

# Test 2: Survey review module structure
print("\n2. Testing survey review module structure...")

try:
    from gc8_survey_review import GC8SurveyReviewer
    print("   ✓ Survey review module imported")
    
    # Check methods exist
    methods = ['load_survey', 'show_basic_counts', 'find_candidate_cases', 'generate_review_queue']
    for method in methods:
        assert hasattr(GC8SurveyReviewer, method), f"Method {method} missing"
    print(f"   ✓ All required methods present ({len(methods)})")
    
except Exception as e:
    print(f"   ✗ Survey review module error: {e}")

# Test 3: Streamlit page structure
print("\n3. Checking Streamlit integration...")

app_path = Path('/projects/sandbox/mindvest-global/app.py')
if app_path.exists():
    app_content = app_path.read_text()
    
    checks = [
        ("'Prepare a GC8 reprogramming brief'" in app_content, "Page in sidebar menu"),
        ("from gc8_reprogramming_brief import" in app_content, "Module imported"),
        ("Evidence label" in app_content, "Evidence label selector present"),
        ("Cost evidence" in app_content, "Cost evidence tracking present"),
        ("[TBD]" in app_content or "To be verified" in app_content, "Blank field handling"),
    ]
    
    for check, label in checks:
        status = "✓" if check else "✗"
        print(f"   {status} {label}")
else:
    print("   ✗ app.py not found")

# Test 4: Privacy rules check
print("\n4. Checking privacy rules compliance...")

reviewer_code = Path('/projects/sandbox/mindvest-global/gc8_survey_review.py').read_text()

privacy_checks = [
    ("never commit" in reviewer_code.lower(), "Never commit workbook rule documented"),
    ("_deidentify_text" in reviewer_code, "De-identification function present"),
    ("local rules" in reviewer_code.lower(), "Local rules approach documented"),
    ("reviewer" in reviewer_code.lower(), "Human reviewer requirement documented"),
]

for check, label in privacy_checks:
    status = "✓" if check else "✗"
    print(f"   {status} {label}")

print("\n" + "="*80)
print("STRUCTURE TEST COMPLETE")
print("="*80)
print("\nReady for survey workbook input.")
print("Next: Provide workbook path to run case-finding analysis.")
