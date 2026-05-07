import requests

def get_cve_info(package_name):
    url = f"https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch={package_name}"

    response = requests.get(url)
    data = response.json()

    vulnerabilities = []

    for item in data.get("vulnerabilities", [])[:5]:
        cve = item["cve"]["id"]
        desc = item["cve"]["descriptions"][0]["value"]

        vulnerabilities.append({
            "cve": cve,
            "description": desc
        })

    return vulnerabilities


if __name__ == "__main__":
    result = get_cve_info("flask")
    print(result)