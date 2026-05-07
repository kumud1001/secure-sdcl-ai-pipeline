from backend.ai_threat_model import analyze_code
from backend.cve_scanner import get_cve_info
from ci.sbom_generator import generate_sbom

def gate(code):
    print("\n📦 Generating SBOM...\n")
    sbom = generate_sbom()

    print("\n🔍 Running CVE scan...\n")
    for comp in sbom["components"][:3]:
        name = comp["name"]
        cves = get_cve_info(name)

        for c in cves:
            print(f"{c['cve']} - {c['description'][:80]}")

    print("\n🤖 AI Security Analysis...\n")
    result = analyze_code(code)
    print(result)

    if "CRITICAL" in result:
        print("\n❌ BLOCKED BY AI SECURITY GATE")
    else:
        print("\n✅ PASSED SECURITY GATE")


if __name__ == "__main__":
    sample_code = "eval(input('test'))"
    gate(sample_code)