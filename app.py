import streamlit as st
import pickle
import pandas as pd

movies_dict = pickle.load(open('movies_dict.pkl','rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl','rb'))

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
        
    return recommended_movies

st.title("Movie Recommender System")


selected_movie_name = st.selectbox(
    "What would you like to watch?",
    movies['title'].values,
    index=None,
    placeholder="Choose a movie..."
)

if st.button('Recommend'):
    if selected_movie_name:
        
        with st.spinner('Finding the best matches for you...'):
            recommendations = recommend(selected_movie_name)
            
        st.subheader(f"Top 5 Recommendations for {selected_movie_name}:")
        for index, name in enumerate(recommendations, start=1):
            st.write(f"{index}. {name}")
    else:
        st.warning("Please select a movie first!")