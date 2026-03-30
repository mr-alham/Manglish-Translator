# Manglish Translator 🇲🇾

> Translate between formal language and real Malaysian Manglish — capturing tone, slang, and cultural context.

---

## 🚀 Inspiration

Manglish is a unique blend of English, Malay, Chinese dialects, and Tamil, forming a culturally rich but informal communication style widely used in Malaysia :contentReference[oaicite:0]{index=0}.

Most translation tools fail to capture:

- Context
- Tone
- Cultural nuance

This project was built to bridge that gap — not just translating words, but translating **how Malaysians actually speak**.

---

## 🧠 What It Does

Manglish Translator is an AI-powered web application that:

### 1. Manglish → Formal

- Converts Manglish into:
  - Formal English
  - Bahasa Melayu
  - Mandarin Chinese
- Detects slang words
- Explains slang meanings
- Analyzes tone (e.g., informal, confrontational)

### 2. Formal → Manglish

- Converts standard language into natural Manglish
- Mimics real conversational style
- Injects local expressions like:
  - _lah_, _meh_, _lor_, _kene_

---

## ⚙️ How We Built It

### Backend

- **Python**
- **FastAPI** — lightweight API server
- **Google Gemini API** — AI language processing

### Frontend

- **HTML**
- **TailwindCSS**
- **Vanilla JavaScript (Fetch API)**

### Flow

User Input → FastAPI → Gemini AI → JSON → UI Update

---

## 🧱 Project Structure

```txt
Manglish-Translator/
│
├── app/
│ └── main.py # FastAPI backend
│
├── frontend/
│ └── index.html # UI
│
├── .env # API keys
├── requirements.txt
└── README.md
```

---

## 🧩 Features

- Dual mode system:
  - Translate (Manglish → Formal)
  - Manglish Mode (Formal → Manglish)
- Real-time API interaction
- Clean UI with dynamic updates
- Tone + slang intelligence layer

---

## ⚠️ Challenges We Ran Into

- **No standard Manglish grammar**
  - Manglish is inconsistent and context-heavy
- **AI JSON formatting issues**
  - Needed strict prompting + cleanup
- **Frontend ↔ Backend sync**
  - Initial static UI didn’t update dynamically
- **Bidirectional translation**
  - Required mode-based logic design

---

## 🏆 Accomplishments

- Built a **bidirectional cultural translator**
- Achieved **structured AI output (JSON)**
- Created a **clean, interactive UI**
- Delivered a **hackathon-ready product**

---

## 📚 What We Learned

- Prompt engineering controls output quality
- Language ≠ grammar, it’s **culture + tone**
- API design should be:
  - simple
  - predictable
  - stateless
- UI responsiveness matters as much as backend accuracy

---

## 🔮 What's Next

- Build a **Manglish dataset (real user inputs)**
- Add **speech-to-text Manglish**
- Train a **custom lightweight model**
- Add **chat mode (conversation style Manglish)**
- Deploy globally (low-latency inference)

---

## 🛠️ Installation

```bash
git clone https://github.com/mr-alham/Manglish-Translator.git
cd Manglish-Translator

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

### 🔐 Environment Variables

Create .env:

```txt
GEMINI_API_KEY=your_api_key_here
```

### ▶️ Run

```Bash
uvicorn app.main:app --reload
```

Open:

- [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 👤 Author

- Alham Ameerul Azhar
- GitHub: [https://github.com/mr-alham](https://github.com/mr-alham)

---
