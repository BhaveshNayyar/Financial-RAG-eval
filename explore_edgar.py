import requests

url = "https://data.sec.gov/submissions/CIK0000320193.json"
headers={"User-Agent": "Bhavesh Nayyar bhaveshnayyar22@gmail.com"}
response=requests.get(url, headers=headers)
data=response.json()

forms=data['filings']['recent']['form']
accession_numbers=data['filings']['recent']['accessionNumber']
dates = data["filings"]["recent"]["filingDate"]
documents = data["filings"]["recent"]["primaryDocument"]

for i in range(len(forms)):
    if forms[i]=="10-K":
        print(dates[i],accession_numbers[i],documents[i]) 

# Find the first 10-K and download it
first_10k_index = None
for i in range(len(forms)):
    if forms[i] == "10-K":
        first_10k_index = i
        break  # Stop as soon as we find it
if first_10k_index is not None:
    accession = accession_numbers[first_10k_index].replace("-", "")
    cik_stripped = str(int(data['cik']))
    doc_url = f"https://www.sec.gov/Archives/edgar/data/{cik_stripped}/{accession}/{documents[first_10k_index]}"
    filing_response = requests.get(doc_url, headers=headers)
    
    with open("apple_10k.html", "w", encoding="utf-8") as f:
        f.write(filing_response.text)
    
    print(f"Downloaded: {documents[first_10k_index]}")
else:
    print("No 10-K filing found")