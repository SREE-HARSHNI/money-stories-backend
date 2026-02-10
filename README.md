## 🚀 Research Tool Implementation (Option B)

This backend implements **Option B – Earnings Call / Management Commentary Summary**
as part of the Tech Intern L2 Assignment.

### 🔹 Flow
1. Upload a PDF or TXT document (earnings call / commentary)
2. Backend extracts text from the document
3. Analyze API processes the text and returns structured insights

---

## 📌 APIs

### 1️⃣ Upload Document
**POST** `/upload`

- Accepts: PDF / TXT
- Extracts text from document
- Returns extracted content (first 1000 chars)

### 2️⃣ Analyze Research Text
**POST** `/analyze`

**Input**
```json


---

## ▶️ How to Run Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload

{
  "text": "Company reported strong revenue growth but also some loss"
}

