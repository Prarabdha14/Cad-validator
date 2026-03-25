def report_console(validation_result):
    """Prints a clean, formatted dashboard output to console."""
    print("\n" + "="*45)
    print(" 🔍 CAD VALIDATION DASHBOARD ")
    print("="*45)
    
    if not validation_result.violations:
        print("\n✅ Compliance Passed! No violations detected.")
        print("="*45 + "\n")
        return

    for v in validation_result.violations:
        status_icon = "❌" if v.risk_score > 0.2 else "⚠️"
        print(f"\n{status_icon} Violation Found: [{v.feature}]")
        print(f"   📐 Current Value : {v.current_value}mm")
        print(f"   📏 Rule Spec     : {'>=' if v.current_value < v.rule_value else '<='} {v.rule_value}mm")
        print(f"   📘 Standard      : {v.standard}")
        print(f"   💡 Fix Suggestion: {v.fix_suggestion}")
        print(f"   📊 Risk Score    : {v.risk_score:.2f}")

    print("\n" + "="*45 + "\n")
