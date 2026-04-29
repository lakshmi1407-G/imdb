from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

driver.get("https://www.imdb.com/chart/top/")
wait = WebDriverWait(driver, 15)

movie_blocks = wait.until(
    EC.presence_of_all_elements_located(
        (By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item")
    )
)

ranks = []
movies = []
ratings = []

print("\n🎬 IMDb Top Movies:\n")

for i, block in enumerate(movie_blocks, start=1):
    # Movie name (safe)
    movie = block.find_element(By.CSS_SELECTOR, "h3").text

    # Rating (safe)
    rating = block.find_element(
        By.CSS_SELECTOR,
        "span.ipc-rating-star--rating"
    ).text

    ranks.append(i)
    movies.append(movie)
    ratings.append(rating)

    print(i, movie, rating)

df = pd.DataFrame({
    "Rank": ranks,
    "Movie": movies,
    "IMDb Rating": ratings
})

df.to_csv("IMDb_Top_250_Movies.csv", index=False)

driver.quit()

print("\n✅ Rank, Movie, Rating saved successfully!")
