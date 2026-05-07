import requests

def enrich_cve(cve_id):
    url = f"https://services.nvd.nist.gov/rest/json/cves/2.0?cveId={cve_id}"

    try:
        res = requests.get(url)
        data = res.json()

        if "vulnerabilities" in data:
            item = data["vulnerabilities"][0]
            return {
                "cve": cve_id,
                "description": item["cve"]["descriptions"][0]["value"],
                "severity": item.get("metrics", {})
            }

    except Exception as e:
        return {"error": str(e)}