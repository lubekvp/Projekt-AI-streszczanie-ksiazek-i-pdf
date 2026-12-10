## AI do tworzenia streszczeń książek w plikach pdf, txt

## Funkcje
- Wgrywanie plików `.pdf` oraz `.txt` w przeglądarce (przeciągnij i upuść).
- Wyciąganie tekstu z dokumentów PDF i podgląd podstawowych statystyk (liczba stron i słów).
- Wybór stylu streszczenia:
  - **Krótkie** (1–2 zwięzłe akapity),
  - **Szczegółowe** (główne wątki, sekcje i wnioski),
  - **W punktach** (lista kluczowych informacji).
- Bezpieczne podawanie klucza API przez plik `.env` lub bezpośrednio w pasku bocznym aplikacji.

## Użyte technologie
- **Python 3.10+**
- **Streamlit** – interfejs w przegladarce
- **Google GenAI SDK (`google-genai`)** – połączenie z modelem `gemini-3.5-flash`
- **pypdf** – odczyt tekstu z plikow PDF
- **python-dotenv** – wczytywanie klucza API z pliku `.env`

## Jak uruchomić projekt na swoim komputerze

### 1. Klonowanie repo
```bash
git clone <link-do-repozytorium>
cd AiStreszczaniePlikow
```

### 2. Utworzenie srodowiska wirtualnego (zalecane)
**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Potrzebne biblioteki
```bash
pip install -r requirements.txt
```

### 4. Uzyskaj darmowy klucz API Gemini
1. Trzeba wejsc na strone [Google AI Studio](https://aistudio.google.com/).
2. Na stronie trzeba kliknac w dashboard i stworzyc nowy klucz api.
3. Skopiuj wygenerowany klucz.

### 5. Dodawanie klucza API
Klucz mozna dodac na dwa sposoby:

- **Sposób 1 (w aplikacji):** Po uruchomieniu programu nalezy wkleic klucz w polu klucz API gemini w pasku bocznym po lewej stronie.

- **Sposob 2 (plik `.env`):** Zmiana nazwy pliku .env.optional na .env:
  ```env
  GEMINI_API_KEY=twoj_klucz_api
### 6. Uruchom aplikację
```bash
streamlit run app.py
```
Po chwili aplikacja otworzy się automatycznie w przeglądarce (zazwyczaj pod adresem `http://localhost:8501`).

## Struktura projektu
```text
AiStreszczaniePlikow/
├── app.py              # Główny kod aplikacji
├── requirements.txt    # Lista wymaganych bibliotek
├── .env.example        # Przykład konfiguracji klucza API
├── .gitignore          # Pliki ignorowane przez Git (m.in. .env i venv)
└── README.md           # Instrukcja uruchomienia projektu
```
