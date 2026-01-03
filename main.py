import re, pyperclip, requests,csv
url = ("https://raga.ai/resources/about")
print(f"Downloading content from {url}...")
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/119.0.0.0 Safari/537.36'
}
response = requests.get(url, headers=headers)
response.raise_for_status()
text = response.text

phone_regex = re.compile(r'\+\d{2}\s+\d{5}\s+\d{5}')


email_regex = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')

ph_list = phone_regex.findall(text)
em_list = email_regex.findall(text)
print(f"Found {len(ph_list)} phone numbers and {len(em_list)} email addresses.")
for i in range(len(ph_list)):
    print(f"Phone {i + 1}: {ph_list[i]}")
for i in range(len(em_list)):
    print(f"Email {i + 1}: {em_list[i]}")

data_to_save = []

for phone in ph_list:
    data_to_save.append({'Type': 'Phone', 'Value': phone})

for email in em_list:
    data_to_save.append({'Type': 'Email', 'Value': email})

filename = "contacts_extracted.csv"
fields = ['Type', 'Value']


with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fields)
    
    writer.writeheader()
    
    writer.writerows(data_to_save)

print(f"\nSuccess! Data saved to {filename}")