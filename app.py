import os
import time
import streamlit as st
from pypdf import PdfReader
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(
    page_title="Streszczanie PDF i książek z AI",
    layout="centered",
)

# Maksymalna liczba znaków wysyłana jednorazowo do darmowego API
MAX_ZNAKOW = 400_000


def wczytaj_tekst_z_pliku(plik):
    """Wycaiaganie tekstu z pliku pdf lub txt"""
    plik.seek(0)
    nazwa = plik.name.lower()

    if nazwa.endswith(".pdf"):
        reader = PdfReader(plik)
        liczba_stron = len(reader.pages)
        fragmenty = []

        for strona in reader.pages:
            tekst_strony = strona.extract_text()
            if tekst_strony:
                fragmenty.append(tekst_strony)

        caly_tekst = "\n".join(fragmenty).strip()
        return caly_tekst, liczba_stron

    elif nazwa.endswith(".txt"):
        caly_tekst = plik.read().decode("utf-8", errors="ignore").strip()
        return caly_tekst, None

    return "", None


def stworz_prompt(tekst, styl):
    if styl == "Krótkie":
        instrukcja = (
            "Napisz krótkie i zwięzłe streszczenie poniższego tekstu po polsku "
            "(maksymalnie 1-2 akapity). Skup się tylko na głównym temacie i najważniejszym przesłaniu."
        )
    elif styl == "Szczegółowe":
        instrukcja = (
            "Napisz szczegółowe streszczenie poniższego tekstu po polsku. "
            "Opisz główne wątki, ważne pojęcia, argumenty lub wydarzenia oraz końcowe wnioski. "
            "Podziel odpowiedź na czytelne sekcje z nagłówkami."
        )
    else: 
        instrukcja = (
            "Streść poniższy tekst po polsku w formie przejrzystej listy najważniejszych punktów. "
            "Każdy punkt powinien krótko i jasno opisywać kluczową informację z dokumentu."
        )

    return f"{instrukcja}\n\n---\nTEKST DO STRESZCZENIA:\n{tekst}"


def streszczaj_tekst(tekst, styl, api_key, model):
    """Wysyła tekst do API Google Gemini i zwraca gotowe streszczenie."""
    client = genai.Client(api_key=api_key)
    prompt = stworz_prompt(tekst, styl)

    for proba in range(3):
        try:
            odpowiedz = client.models.generate_content(
                model=model,
                contents=prompt,
            )
            return odpowiedz.text
        except Exception as e:
            if "503" in str(e) and proba < 2:
                time.sleep(2)
            else:
                raise



st.title("AI Streszczanie plików PDF i książek")
st.write(
    "Wgraj plik PDF lub TXT"
    "wybierz styl streszczenia i kliknij przycisk poniżej."
)

with st.sidebar:
    st.header("Ustawienia")
    klucz_z_env = os.getenv("GEMINI_API_KEY", "")
    api_key = st.text_input(
        "Klucz API Gemini",
        value=klucz_z_env,
        type="password",
        help="Mozna tutaj wpisać klucz API albo w pliku .env",
    )
    model = st.selectbox(
        "Wybierz model Gemini",
        options=[
            "gemini-3.8-flash",
            "gemini-3.5-flash-lite",
            "gemini-3.6-flash",
        ],
        help="Jeśli model jest przeciążony, polecam wybrac gemini-3.5-flash-lite",
    )

wgrany_plik = st.file_uploader(
    "Wybierz plik do streszczenia",
    type=["pdf", "txt"],
)

styl = st.radio(
    "Wybierz styl streszczenia:",
    options=["Krótkie", "Szczegółowe", "W punktach"],
    horizontal=True,
)

if wgrany_plik is not None:
    try:
        tekst, liczba_stron = wczytaj_tekst_z_pliku(wgrany_plik)
    except Exception as e:
        st.error(f"Nie udało się odczytać pliku: {e}")
        st.stop()

    if not tekst:
        st.warning(
            "Nie udało się wyciągnąć tekstu z tego pliku. "
            "Jeśli to zeskanowany PDF (same obrazki bez warstwy tekstowej), "
            "program nie będzie w stanie go odczytać."
        )
        st.stop()

    liczba_slow = len(tekst.split())
    if liczba_stron is not None:
        st.info(f"Wczytano plik PDF: **{liczba_stron} stron**, ok. **{liczba_slow} słów**.")
    else:
        st.info(f"Wczytano plik TXT: ok. **{liczba_slow} słów**.")

    if len(tekst) > MAX_ZNAKOW:
        st.warning(
            f"Plik jest bardzo długi ({len(tekst)} znaków). "
            f"Wysłane zostanie pierwsze {MAX_ZNAKOW} znaków aby zmieścić się w limicie API"
        )
        tekst = tekst[:MAX_ZNAKOW]

    if st.button("Streść", type="primary"):
        if not api_key:
            st.error("Podaj najpierw klucz API Gemini w panelu po lewej stronie albo w pliku .env")
        else:
            with st.spinner("Gemini tworzy streszczenie.."):
                try:
                    streszczenie = streszczaj_tekst(tekst, styl, api_key, model)
                    st.subheader("Gotowe streszczenie")
                    st.markdown(streszczenie)
                except Exception as e:
                    if "503" in str(e):
                        st.warning(
                            "Wybrany model jest chwilowo przeciążony (błąd 503). "
                            "Spróbuj ponownie za chwilę albo wybierz inny model w panelu po lewej stronie."
                        )
                    else:
                        st.error(f"Wystąpił błąd podczas łączenia z API Gemini: {e}")
