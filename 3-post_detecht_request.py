import json

import requests


def main() -> None:
    url = "https://meetingpointappfuncs.azurewebsites.net/api/Upd_detecht"
    payload = {
        "file_path": "/Competitors Detecht/Kesimpta Competitors",
        "project": "Kesimpta's competitors",
        "file_name": "Gx-Bx Regulatory Information Kesimpta competitors.xlsx",
    }
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    response = requests.post(url, json=payload, headers=headers, timeout=30)
    print(f"Status code: {response.status_code}")
    try:
        response.raise_for_status()
    except requests.HTTPError as exc:  # pragma: no cover - helpful for manual runs
        print(f"Request failed: {exc}")
        print(response.text)
        return

    content_type = response.headers.get("Content-Type", "")
    if "json" in content_type:
        print(json.dumps(response.json(), indent=2))
    else:
        print(response.text)


if __name__ == "__main__":
    main()
