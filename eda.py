import pandas as pd 
import matplotlib.pyplot as plt

df = pd.read_csv("dataset/netflix_titles.csv")
type_counts = df["type"].value_counts()
type_counts.plot(kind="bar")
plt.title("Movies Vs Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Count")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("screenshots/movies_vs_tvshows.png")
plt.show()
country_counts = (
    df["country"]
    .str.split(", ")
    .explode()
    .value_counts()
    .head(10)
)
country_counts.sort_values().plot(kind="barh",figsize=(8,5))
plt.title("top 10 countries with netflix content")
plt.xlabel("number of titles")
plt.ylabel("country")

plt.tight_layout()
plt.savefig("screenshots/top_countries.png")
plt.show()
genre_counts = (
    df["listed_in"]
    .str.split(", ")
    .explode()
    .value_counts()
    .head(10)
)
genre_counts.sort_values().plot(kind="barh",figsize=(8,5))
plt.title("Top 10 genres on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

plt.tight_layout()
plt.savefig("screenshots/top_genres.png")
plt.show()
df["date_added"] = pd.to_datetime(
    df["date_added"].str.strip(),
    errors="coerce"
)

yearly_content = (
    df["date_added"]
    .dt.year
    .value_counts()
    .sort_index()
)

yearly_content.plot(kind="line", figsize=(10, 5), marker="o")

plt.title("Content Added to Netflix Over the Years")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.grid(True)

plt.tight_layout()
plt.savefig("screenshots/content_by_year.png")
plt.show()
rating_counts = (
    df["rating"]
    .value_counts()
    .head(10)
)

rating_counts.plot(kind="bar", figsize=(8, 5))

plt.title("Top 10 Content Ratings on Netflix")
plt.xlabel("Rating")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("screenshots/ratings_distribution.png")
plt.show()