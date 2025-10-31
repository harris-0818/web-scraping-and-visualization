# %%
import requests as rq
from bs4 import BeautifulSoup

# %%
url = "https://moviedata-theta.vercel.app/"

# %%
response = rq.get(url)

# %%
print(response.status_code)

# %%
print(response.text)

# %%
soup = BeautifulSoup(response.text, "lxml")

# %%
print(soup.prettify())

# %%
first_card = soup.find(class_='card')

# %%
print(first_card.prettify())

# %%
first_card.find(class_='card-title').text.strip()

# %%
first_card.find(class_='card-text').text.strip()

# %%
movie_cards = soup.find_all(class_='card')

# %%
print(movie_cards[3].prettify())

# %%
movie_data = []

# %%
for movie in movie_cards:
  title = movie.find(class_='card-title').text.strip()
  tag_line = movie.find(class_='card-text').text.strip()
  year = movie.find(class_='movie-year').text.strip()
  rating = movie.find(class_='movie-rating').text.strip()
  genre = movie.find(class_='movie-genre').text.strip()
  certificate = movie.find(class_='movie-certificate').text.strip()
  run_time = movie.find(class_='movie-run-time').text.strip()
  budget = movie.find(class_='movie-budget').text.strip()
  revenue = movie.find(class_='movie-revenue').text.strip()

  movie = {
      'title': title,
      'tag_line': tag_line,
      'year': year,
      'rating': rating,
      'genre': genre,
      'certificate': certificate,
      'run-time': run_time,
      'budget': budget,
      'revenue': revenue
  }

  movie_data.append(movie)

# %%
movie_data[-1]['tag_line']

# %%
import pandas as pd

# %%
movies_df = pd.DataFrame(movie_data)

# %%
movies_df

# %%
movies_df[['title', 'genre', 'budget']]

# %%
movies_df.head()

# %%
movies_df.tail()

# %%
movies_df.describe()

# %%
movies_df.dtypes

# %%
movies_df['budget'] = movies_df['budget'].str.replace(',', '')

# %%
movies_df['budget']

# %%
movies_df['revenue'] = movies_df['revenue'].str.replace(',', '')

# %%
movies_df['revenue']

# %%
movies_df['year'] = pd.to_numeric(movies_df['year'], errors = 'coerce')

# %%
movies_df.dtypes

# %%
movies_df['rating'] = pd.to_numeric(movies_df['rating'], errors = 'coerce')
movies_df['run-time'] = pd.to_numeric(movies_df['run-time'], errors = 'coerce')
movies_df['budget'] = pd.to_numeric(movies_df['budget'], errors = 'coerce')
movies_df['revenue'] = pd.to_numeric(movies_df['revenue'], errors = 'coerce')

# %%
movies_df.dtypes

# %%
movies_df

# %%
movies_df.describe()