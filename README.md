<<<<<<< HEAD
# 🎬 Movie Recommendation System

A **Content-Based Movie Recommendation System** built using **Machine Learning, NLP, and Streamlit**.  
This application recommends movies similar to a selected movie based on metadata such as overview, genres, keywords, cast, and director.

The app also displays **movie posters automatically using API integration**.

---

## 🚀 Features

✅ Content-based movie recommendation  
✅ NLP preprocessing and vectorization  
✅ Cosine similarity based recommendations  
✅ Movie posters fetched dynamically using API  
✅ Interactive UI using Streamlit  
✅ Fast recommendations using precomputed similarity matrix

---

## 🧠 How It Works

1. Movie datasets are merged and cleaned.
2. Important metadata such as:

- Overview
- Genres
- Keywords
- Cast
- Director

are combined into a single **tags column**.

3. NLP preprocessing is applied:

- Lowercasing
- Tokenization
- Stemming

4. Text data is converted into vectors using:

- CountVectorizer

5. Similarity between movies is calculated using:

- Cosine Similarity

6. When a user selects a movie:

- Similar movies are identified.
- Posters are fetched using API calls.

---

## 🛠️ Tech Stack

- Python
- Pandas
- Scikit-learn
- NLTK
- Streamlit
- Requests
- python-dotenv

---

## 📂 Project Structure

Movie_Recommendation_System/

├── app.py  
├── movies.pkl  
├── similarity.pkl  
├── .env  
├── .gitignore
├── requirements.txt 
└── README.md  

---

## ⚙️ Installation

Clone the repository:

```
git clone <your-repository-link>
```

Move into the project directory:

```
cd Movie_Recommendation_System
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root directory.

Example:

```
API_KEY_TMDB=your_api_key_here
```

---

## ▶️ Run The Application

Start Streamlit server:

```
streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

## 📸 Application Usage

1. Select a movie from the dropdown.
2. Click **Recommend**.
3. Top 5 similar movies will appear with posters.

---

## 👨‍💻 Author

Ashish Kushwaha

---


