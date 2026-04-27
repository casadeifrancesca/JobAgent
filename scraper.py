import os
from dotenv import load_dotenv
from firecrawl import FirecrawlApp

# Carico la chiave dal file .env
load_dotenv()
api_key = os.getenv("FIRECRAWL_API_KEY")

# Inizializzo l'app di Firecrawl
app = FirecrawlApp(api_key=api_key)

def get_job_description(url):
    print(f"Scansione in corso: {url}...")
    try:
        # Chiedo a Firecrawl di estrarre il contenuto. 
        # Nelle versioni recenti, i parametri si passano direttamente come dizionario.
        # Se 'scrape_url' dà problemi, usiamo la sintassi universale.
        
        response = app.scrape_url(
            url, 
            {
                'formats': ['markdown'],
                'onlyMainContent': True  # Questo aiuta a eliminare i menu del sito
            }
        )

        # Gestisco il risultato
        if isinstance(response, dict):
            return response.get('markdown', "Errore: markdown non trovato.")
        return getattr(response, 'markdown', str(response))

    except Exception as e:
        # Se c'è ancora un errore con 'params', proviamo la versione super-semplificata
        try:
            print("Tentativo di scansione semplificata...")
            response = app.scrape_url(url)
            return response.get('markdown', str(response))
        except Exception as e_final:
            return f"Errore definitivo durante la scansione: {e_final}"

# --- TEST RAPIDO ---
if __name__ == "__main__":
    # Prova con un URL reale di un annuncio che mi interessa
    test_url = "https://euraxess.ec.europa.eu/jobs/419193"
    contenuto_pulito = get_job_description(test_url)

    print("\n--- TESTO ESTRATTO (Primi 1000 caratteri) ---")
    print(contenuto_pulito[:1000])
