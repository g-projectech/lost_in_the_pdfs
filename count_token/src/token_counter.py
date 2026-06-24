import fitz 
from google import genai 

def count_gemini_tokens(pdf_paths):

    client = genai.Client(api_key="API_KEY")
    
    total_words = 0
    total_tokens = 0
    
    for path in pdf_paths:
        text = ""
        # 1. Estrai il testo dal PDF
        with fitz.open(path) as doc:
            for page in doc:
                text += page.get_text() + " "
                
        words = len(text.split())
        total_words += words
      
        response = client.models.count_tokens(
            model="gemini-2.5-pro", 
            contents=text
        )
        tokens = response.total_tokens
        total_tokens += tokens
        
        print(f"File: {path} | Parole: {words} | Token (Gemini Pro): {tokens}")
        
    print("-" * 40)
    print(f"TOTALE CORPUS | Parole: {total_words} | Token (Gemini Pro): {total_tokens}")

pdf_files = [
    "1Interpolazione.pdf",
    "2Interpolazione_tratti.pdf",
    "3Approssimazione.pdf"
]

count_gemini_tokens(pdf_files)
