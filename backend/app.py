from cve_enrichment import enrich_cve
from ai_engine import analyze_security
from security_gate import evaluate_risk


def pipeline(code_diff, vulns):

    ai_result = analyze_security(code_diff)

    enriched = []
    for v in vulns:
        enriched.append(enrich_cve(v.get("id", "")))

    decision = evaluate_risk(enriched, ai_result)

    return {
        "ai": ai_result,
        "cve": enriched,
        "decision": decision
    }


if __name__ == "__main__":
    sample_vulns = [{"id": "CVE-2024-1234"}]

    result = pipeline("auth bypass vulnerability", sample_vulns)

    print(result)