import requests
import pdfplumber
import json
from io import BytesIO

# Download the PDF
url = "https://www.redalyc.org/journal/140/14060241008/14060241008.pdf"
print("Descargando PDF...")
response = requests.get(url)

if response.status_code == 200:
    print("PDF descargado exitosamente. Extrayendo texto...")
    
    # Extract text from PDF
    pdf_file = BytesIO(response.content)
    full_text = ""
    
    with pdfplumber.open(pdf_file) as pdf:
        print(f"Total de páginas: {len(pdf.pages)}")
        for i, page in enumerate(pdf.pages):
            text = page.extract_text()
            if text:
                full_text += f"\n--- Página {i+1} ---\n{text}"
    
    # Save extracted text
    with open('/vercel/sandbox/pdf_content.txt', 'w', encoding='utf-8') as f:
        f.write(full_text)
    
    print(f"\nTexto extraído exitosamente. Total de caracteres: {len(full_text)}")
    print("\nPrimeros 2000 caracteres:")
    print(full_text[:2000])
else:
    print(f"Error al descargar el PDF. Código de estado: {response.status_code}")
