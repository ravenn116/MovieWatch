# MovieWatch
A web-based movie watchlist application that allows users to add,search, manage, and track movies they've either watched or want to watch.
# Features
- Add Movies: Add movies to a personalized watchlist using the title, genre, relase year, and viewiing status.
- View Movies: Display movies saved in the watchlist.
- Update Movies: Edit movie all movie information.
- Delete Movies: Remove movies from the watchlist.
- Search Movies: Search for movies by title.
- Filter Movies: Filter the watchlist by viewing status, including "Watched" and "Want to Watch."
- Movie Posters: Display movie posters alongside movie information when poster images are available.
# Technologies Used
- Python: Application programming language.
- Flask: Web framework used to build the application.
- MySQL: Database used to store movie information.
- Aiven: Cloud-hosted MySQL database service.
- HTML/CSS: Used to structure and style the user interface.
- Google Colab: Development and execution environment.
# Application Functionality
- Create: Add a new movie to the watchlist.
- Read: Retrieve and display saved movies.
- Update: Modify existing movie information.
- Delete: Remove a selected movie from the database
# How to Run Completed Application
# Prerequisites
Before running MovieWatch, make sure you have:
- Python installed
- A MySQL database hosted through Aiven
- The project files downloaded from GitHub
# 1. Download the Project
- Download the ZIP file from GitHub.
- Extract the ZIP file and open the project folder.
# 2. Install Dependencies
- Open a terminal in the project folder and install the required Python packages:
pip install -r requirements.txt
# 3. Configure the MySQL Database Connection
The application connects to a MySQL database hosted through Aiven.
Set the following environment variables using your own Aiven database credentials:
- MYSQL_HOST – Database hostname
- MYSQL_PORT – Database port
- MYSQL_DATABASE – Database name
- MYSQL_USER – Database username
- MYSQL_PASSWORD – Database password
The database must contain the movies table used by the application.
# 4. Run the Flask Application
Open a terminal in the project folder and run:
python MovieWatch_with_separate_search_and_filter.py
# 5. Open MovieWatch 
Once the Flask application starts, open your web browser and visit:
http://127.0.0.1:5000
The MovieWatch homepage will display your movie watchlist and allow you to add, view, update, delete, search, and filter movies.

