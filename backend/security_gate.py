from backend.ai_threat_model import analyze_code
from backend.cve_scanner import get_cve_info

def gate(code, dependency="flask"):
    print("\n🔍 Checking CVEs...\n")

    cves = get_cve_info(dependency)

    for c in cves:
        print(c["cve"], "-", c["description"][:80])

    print("\n🤖 AI Analysis...\n")
    result = analyze_code(code)

    print(result)

    if "CRITICAL" in result or len(cves) > 3:
        print("\n❌ BLOCKED BY SECURITY GATE")
    else:
        print("\n✅ PASSED SECURITY GATE")


if __name__ == "__main__":
    sample_code = "eval(input('test'))"
    gate(sample_code, "flask")