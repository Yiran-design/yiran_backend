import requests

files = [
    ("files", open("3-3XYHOGP.txt", "rb")),
    ("files", open("ASD-WC-20250089-PP.pdf", "rb")),
    ("files", open("emailcontent_3-3XYHOGP.txt", "rb")),
    ("files", open("RCC#84495350.pdf", "rb"))
]

response = requests.post("http://127.0.0.1:8000/process_batch", files=files)
print(response.json())
