import streamlit as st
import pickle
import requests

# Load data
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# Fetch movie poster
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=25f14bdb1ae3439e6c84a5c154457e32&language=en-US"

    print("Movie ID:", movie_id)
    print("URL:", url)

    response = requests.get(url)
    data = response.json()

    print("Response:", data)

    poster_path = data.get("poster_path")

    if poster_path is None:
        return None

    return "https://image.tmdb.org/t/p/w500" + poster_path


# Recommend movies
def recommend(selected_movie_name):
    movie_index = movies[movies['title'] == selected_movie_name].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movies = []
    recommended_posters = []

    for i in movies_list[1:6]:
        movie_id = movies.iloc[i[0]].movie_id

        print("Movie Name:", movies.iloc[i[0]].title)
        print("Movie ID:", movie_id)

        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_posters


# Streamlit UI
movie_names = movies['title'].values

st.title("Movie Recommender System")

selected_movie_name = st.selectbox(
    "Select Movie",
    movie_names
)

if st.button("Recommend"):
    names, posters = recommend(selected_movie_name)

    cols = st.columns(5)

    for i in range(5):
        with cols[i]:
            st.text(names[i])

            if posters[i] is not None:
                st.image(posters[i])
            else:
                st.write("Poster not available")