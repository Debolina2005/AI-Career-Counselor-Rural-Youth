# 🎓 AI Career Counselor for Rural Youth

An AI-powered career guidance platform that helps rural students discover career opportunities, government schemes, scholarships, and skill development programs based on their educational background and interests.

Built using Retrieval-Augmented Generation (RAG), FAISS Vector Database, Sentence Transformers, OCR, and Streamlit.

---

## 🚀 Features

✅ Career recommendations based on student interests

✅ Scholarship information retrieval

✅ Government scheme guidance

✅ Skill development recommendations

✅ PDF document ingestion

✅ OCR support for scanned PDFs

✅ Semantic search using embeddings

✅ Fast vector similarity search with FAISS

✅ User-friendly Streamlit interface

---

## 🏗️ System Architecture

```text
                PDF Documents
                       │
                       ▼
              OCR Extraction
                 (RapidOCR)
                       │
                       ▼
                Text Cleaning
                       │
                       ▼
              Text Chunking
      (RecursiveCharacterTextSplitter)
                       │
                       ▼
             Sentence Embeddings
       (all-MiniLM-L6-v2 Transformer)
                       │
                       ▼
                FAISS Index
                       │
                       ▼
              Similarity Search
                       │
                       ▼
              Career Guidance
                       │
                       ▼
              Streamlit Frontend



📂 Project Structure


career-counselling-rural-youth/
│
├── app.py
├── career_bot.py
├── ingest.py
├── vector_store.py
├── requirements.txt
│
├── PDFs/
│   ├── Career_Guidance_and_Skill_Development.pdf
│   ├── Computer_Science_Careers.pdf
│   ├── Government_Schemes_for_Youth.pdf
│   └── Scholarships_and_Higher_Education.pdf
│
├── career_data.txt
├── career_index.faiss
├── chunks.pkl
│
└── README.md



🛠️ Technology Stack
Frontend
   :Streamlit
NLP & AI
   Sentence Transformers
   :LangChain
Vector Database
   :FAISS
OCR
   :RapidOCR
Programming Language
   :Python

⚙️ Installation

Clone repository:

git clone https://github.com/Debolina2005/AI-Career-Counselor-Rural-Youth.git

cd AI-Career-Counselor-Rural-Youth

Install dependencies:

pip install -r requirements.txt

📚 Data Ingestion

Extract text from PDFs:

python ingest.py

Expected Output:

career_data.txt created

🧠 Create Vector Database
python vector_store.py

Expected Output:

Vector Database Created

Files Generated:

career_index.faiss
chunks.pkl

▶️ Run Application
streamlit run app.py

Open:

http://localhost:8501

🎯 Use Cases
 :Rural student career guidance
 :Scholarship discovery
 :Government scheme awareness
 :Skill development planning
 :Educational counselling


📈 Future Enhancements
 :Multilingual support
 :Voice interaction
 :LLM integration (Gemini/OpenAI)
 :Chatbot interface
 :Personalized career roadmap
 :Cloud deployment


👩‍💻 Author
Debolina Singha
2nd Year Engineering Student
AI & Machine Learning Enthusiast