import streamlit as st
import pickle
import requests 
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY_TMDB = os.getenv('API_KEY_TMDB')

movies = pickle.load(open('movies.pkl','rb'))
similarity = pickle.load(open('similarity.pkl','rb'))

def fetch_posters(movie_id):
    url=f'https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY_TMDB}&language=en-US'
    data = requests.get(url).json()
    poster_path = data['poster_path']
    if poster_path:
        full_path = 'https://image.tmdb.org/t/p/w500/'+poster_path
    else:
        return "https://via.placeholder.com/500x750?text=No+Image"
    return full_path

# fetch_posters(2)

def recommend(movie):
    movie_index= movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]

    recommended_movies=[]
    recommended_posters=[]
    for i in movie_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_posters(movie_id))
        
    return recommended_movies,recommended_posters

st.title("Movie Recommender App")
st.write("This is a simple Streamlit app.")

selected_movies= st.selectbox(
    'select a movie',movies['title'].values
)

# Button
if st.button("Recommend"):

    name,posters = recommend(selected_movies)
    col1,col2,col3,col4,col5 = st.columns(5)
    
    with col1:
        st.image(posters[0])
        st.write(name[0])
        
    with col2:
        st.image(posters[1])
        st.write(name[1])
        
    with col3:
        st.image(posters[2])
        st.write(name[2])
        
    with col4:
        st.image(posters[3])
        st.write(name[3])
        
    with col5:
        st.image(posters[4])
        st.write(name[4])
    