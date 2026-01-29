import os
import requests

def download_file(url, output_path):
    print(f"Downloading {url} to {output_path}")
    response = requests.get(url, verify=False, stream=True)
    if response.status_code == 200:
        with open(output_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
    else:
        print(f"Failed to download {url}. Status code: {response.status_code}")
        exit(1)

def main():
    base_url = "https://ice.ntp.niehs.nih.gov/downloads/DataonICE/"
    files = [
        "acute_oral.xlsx",
        "acute_dermal.xlsx",
        "acute_inhalation.xlsx",
        "skin_sensitization.xlsx",
        "endocrine.xlsx",
        "cancer.xlsx",
        "dart.xlsx",
        "eye_irritation.xlsx",
        "skin_irritation.xlsx"
    ]
    
    os.makedirs("download", exist_ok=True)
    
    for filename in files:
        url = base_url + filename
        output_path = os.path.join("download", filename)
        download_file(url, output_path)

if __name__ == "__main__":
    main()
