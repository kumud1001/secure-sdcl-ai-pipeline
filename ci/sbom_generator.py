import subprocess
import json

def generate_sbom():
    result = subprocess.run(
        ["pip", "freeze"],
        capture_output=True,
        text=True
    )

    packages = result.stdout.split("\n")

    sbom = {
        "components": [
            {"name": p.split("==")[0], "version": p.split("==")[1] if "==" in p else "unknown"}
            for p in packages if p
        ]
    }

    with open("sbom.json", "w") as f:
        json.dump(sbom, f, indent=2)

    return sbom

if __name__ == "__main__":
    print(generate_sbom())