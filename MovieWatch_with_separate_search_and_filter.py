import os
import mysql.connector
from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

DB_CONFIG = {
    "host": os.environ.get("MYSQL_HOST"),
    "port": int(os.environ.get("MYSQL_PORT", "3306")),
    "database": os.environ.get("MYSQL_DATABASE"),
    "user": os.environ.get("MYSQL_USER"),
    "password": os.environ.get("MYSQL_PASSWORD"),
    "ssl_disabled": False,
}


def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)


POSTER_URLS = {
    "the cheetah girls": "https://peliculas.lavanguardia.com/imagenes/w1280/7XOJqR8WErIm1ZqytABCEuUke1C.jpg",
    "obsession": "https://www.upcominghorrormovies.com/sites/default/files/obsession_ver8_xxlg.jpg",
    "high school musical": "https://www.impawards.com/2006/posters/high_school_musical_ver1.jpg",
    "mulan": "https://www.impawards.com/1998/posters/mulan_ver1.jpg",
    "titanic": "https://www.originalfilmart.com/cdn/shop/products/titanic_1997_styleA_original_film_art_ff6e5718-c79d-4bfd-850b-1068970032f2_5000x.jpg?v=1668710472",
    "avengers: infinity war": "https://image.tmdb.org/t/p/w500/7WsyChQLEftFiDOVTGkv3hFpyyt.jpg",
    "avengers: endgame": "https://image.tmdb.org/t/p/w500/or06FN3Dka5tukK1e9sl16pB3iy.jpg",
}
PAGE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>MovieWatch | Your personal movie list</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Outfit:wght@500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root { --bg: #100e14; --panel: #1b1822; --panel2: #231f2c; --text: #f7f2fa;
                --muted: #aaa1b3; --pink: #f06aa8; --pink2: #ff91c2; --line: #37303f; }
        * { box-sizing: border-box; }
        body { margin: 0; min-height: 100vh; color: var(--text); background: var(--bg);
               font-family: 'DM Sans', Arial, sans-serif; }
        a { color: inherit; }
        .topbar { border-bottom: 1px solid var(--line); background: rgba(27,24,34,.92); }
        .nav { max-width: 1120px; margin: auto; padding: 19px 24px; display: flex;
               align-items: center; justify-content: space-between; }
        .brand { font: 800 25px 'Outfit', sans-serif; letter-spacing: -.7px; }
        .brand span { color: var(--pink); }
        .nav-note { color: var(--muted); font-size: 13px; }
        .container { max-width: 1120px; margin: auto; padding: 46px 24px 70px; }
        .hero { padding: 32px; border: 1px solid #493044; border-radius: 22px;
                background: radial-gradient(circle at 88% 15%, rgba(240,106,168,.22), transparent 34%),
                            linear-gradient(120deg, #251b2b, #1a1721 65%); }
        .eyebrow { color: var(--pink2); text-transform: uppercase; letter-spacing: 2px;
                   font-size: 11px; font-weight: 700; }
        h1 { margin: 10px 0 8px; font: 700 clamp(30px, 5vw, 44px) 'Outfit', sans-serif;
             letter-spacing: -1px; }
        .hero p { margin: 0; max-width: 600px; color: #c5bdcc; line-height: 1.6; }
        .section-heading { margin: 38px 0 17px; display: flex; align-items: end;
                           justify-content: space-between; gap: 12px; }
        h2 { margin: 0; font: 600 23px 'Outfit', sans-serif; }
        .subheading { color: var(--muted); font-size: 13px; margin-top: 5px; }
        .form-panel { padding: 24px; border: 1px solid var(--line); border-radius: 18px;
                      background: var(--panel); }
        .form-grid { display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 17px; }
        .search-filter-grid { display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 18px; margin-bottom: 18px; }
        .field label { display: block; margin-bottom: 8px; color: #d9d1df; font-size: 13px; font-weight: 600; }
        input, select { width: 100%; min-height: 45px; padding: 11px 13px; border-radius: 10px;
                        border: 1px solid #494151; background: #131119; color: var(--text);
                        font: inherit; outline: none; }
        input:focus, select:focus { border-color: var(--pink); box-shadow: 0 0 0 3px rgba(240,106,168,.13); }
        button { border: 0; border-radius: 10px; padding: 12px 19px; cursor: pointer;
                 font: 700 14px 'DM Sans', sans-serif; }
        .primary { margin-top: 18px; color: #24131d; background: var(--pink);
                   transition: background .2s, transform .2s; }
        .primary:hover { background: var(--pink2); transform: translateY(-1px); }
        .message { margin: 18px 0 0; padding: 12px 15px; border: 1px solid #75415d;
                   border-radius: 10px; background: #2c1c2a; color: #ffc2dc; }
        .movie-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 17px; }
        .movie-card { overflow: hidden; display: flex; flex-direction: column; min-width: 0;
                      border: 1px solid var(--line); border-radius: 16px;
                      background: linear-gradient(145deg, var(--panel2), var(--panel));
                      transition: transform .2s, border-color .2s; }
        .movie-card:hover { transform: translateY(-3px); border-color: #76506a; }
        .poster-wrap { height: 285px; position: relative; overflow: hidden; background: #2a2030; }
        .poster { width: 100%; height: 100%; display: block; object-fit: cover; }
        .poster-fallback { width: 100%; height: 100%; display: flex; flex-direction: column;
                           align-items: center; justify-content: center; gap: 12px; padding: 20px;
                           text-align: center; background: radial-gradient(circle at top, #65405d, #211a2b 70%); }
        .poster-fallback span { font-size: 42px; }
        .poster-fallback strong { font: 700 21px 'Outfit', sans-serif; }
        .movie-info { padding: 16px 18px 18px; }
        .movie-top { display: flex; justify-content: space-between; align-items: start; gap: 10px; }
        .movie-icon { width: 38px; height: 38px; display: grid; place-items: center; flex: 0 0 auto;
                      border-radius: 11px; background: rgba(240,106,168,.13); font-size: 19px; }
        .movie-card h3 { margin: 13px 0 5px; font: 600 18px 'Outfit', sans-serif; }
        .movie-meta { color: var(--muted); font-size: 13px; }
        .status { display: inline-block; padding: 5px 9px; border-radius: 30px;
                  background: rgba(240,106,168,.13); color: #ffacd0; font-size: 11px; font-weight: 700; }
        .actions { display: flex; align-items: center; gap: 13px; margin-top: 18px; }
        .actions a { color: var(--pink2); text-decoration: none; font-size: 13px; font-weight: 700; }
        .actions a:hover { text-decoration: underline; }
        .actions form { margin: 0; }
        .delete { padding: 7px 11px; border: 1px solid #59404e; color: #e8c3d4; background: transparent; font-size: 12px; }
        .delete:hover { border-color: var(--pink); color: white; }
        .empty { padding: 28px; border: 1px dashed #514657; border-radius: 15px;
                 color: var(--muted); text-align: center; background: var(--panel); }
        footer { padding: 25px; border-top: 1px solid var(--line); color: #82798b;
                 text-align: center; font-size: 12px; }
        @media (max-width: 620px) { .poster-wrap { height: 250px; } .container { padding: 28px 16px 50px; }
            .nav { padding: 16px; } .hero { padding: 24px; } .form-grid, .search-filter-grid { grid-template-columns: 1fr; }
            .form-panel { padding: 18px; } .nav-note { display: none; } }
    </style>
</head>
<body>
    <header class="topbar">
        <nav class="nav">
            <div class="brand">Movie<span>Watch</span></div>
            <div class="nav-note">Your movies. Your watchlist. Your next favorite.</div>
        </nav>
    </header>

    <main class="container">
        <section class="hero">
            <div class="eyebrow">Your personal movie collection</div>
            <h1>Keep track of what you love.</h1>
            <p>Save the movies you want to watch, keep up with the ones you've seen, and build your own little corner of cinema.</p>
        </section>

        <div class="section-heading">
            <div><h2>Add a movie</h2><div class="subheading">Add a title to your personal collection.</div></div>
        </div>
        <section class="form-panel">
            <form method="POST" action="{{ url_for('home') }}">
                <div class="form-grid">
                    <div class="field">
                        <label for="title">Movie title</label>
                        <input id="title" name="title" placeholder="e.g. The Princess and the Frog" required maxlength="255">
                    </div>
                    <div class="field">
                        <label for="genre">Genre</label>
                        <input id="genre" name="genre" placeholder="e.g. Animation" required maxlength="100">
                    </div>
                    <div class="field">
                        <label for="release_year">Release year</label>
                        <input id="release_year" name="release_year" type="number" min="1888" max="2100" placeholder="e.g. 2009" required>
                    </div>
                    <div class="field">
                        <label for="viewing_status">Viewing status</label>
                        <select id="viewing_status" name="viewing_status" required>
                            <option value="Want to Watch">Want to Watch</option>
                            <option value="Watched">Watched</option>
                        </select>
                    </div>
                </div>
                <button class="primary" type="submit">＋ Add to Watchlist</button>
            </form>
            {% if message %}<p class="message">{{ message }}</p>{% endif %}
        </section>

        <div class="section-heading">
            <div><h2>My watchlist</h2><div class="subheading">Your movie collection, all in one place.</div></div>
        </div>

        <div class="search-filter-grid">
            <section class="form-panel">
                <form method="GET" action="{{ url_for('home') }}">
                    <div class="field">
                        <label for="search">Search by movie title</label>
                        <input id="search" name="search" type="search"
                               placeholder="e.g. Mulan"
                               value="{{ search_term }}">
                    </div>
                    <button class="primary" type="submit">Search</button>
                    {% if search_term %}
                        <a href="{{ url_for('home') }}" style="display:inline-block; margin:18px 0 0 12px; color:var(--pink2); text-decoration:none; font-weight:700;">Clear search</a>
                    {% endif %}
                </form>
            </section>

            <section class="form-panel">
                <form method="GET" action="{{ url_for('home') }}">
                    <div class="field">
                        <label for="status">Filter by viewing status</label>
                        <select id="status" name="status">
                            <option value="">All movies</option>
                            <option value="Want to Watch" {% if status_filter == "Want to Watch" %}selected{% endif %}>Want to Watch</option>
                            <option value="Watched" {% if status_filter == "Watched" %}selected{% endif %}>Watched</option>
                        </select>
                    </div>
                    <button class="primary" type="submit">Filter</button>
                    {% if status_filter %}
                        <a href="{{ url_for('home') }}" style="display:inline-block; margin:18px 0 0 12px; color:var(--pink2); text-decoration:none; font-weight:700;">Clear filter</a>
                    {% endif %}
                </form>
            </section>
        </div>

        {% if movies %}
            <section class="movie-grid">
                {% for movie in movies %}
                    <article class="movie-card">
                        <div class="poster-wrap">
                            {% if movie[5] %}
                                <img class="poster" src="{{ movie[5] }}" alt="Movie poster for {{ movie[1] }}"
                                     onerror="this.style.display='none'; this.nextElementSibling.style.display='flex';">
                            {% endif %}
                            <div class="poster-fallback" {% if movie[5] %}style="display:none"{% endif %}>
                                <span>🎬</span><strong>{{ movie[1] }}</strong>
                            </div>
                        </div>
                        <div class="movie-info">
                            <div class="movie-top"><span class="status">{{ movie[4] }}</span></div>
                            <h3>{{ movie[1] }}</h3>
                            <div class="movie-meta">{{ movie[2] }} · {{ movie[3] }}</div>
                        <div class="actions">
                            <a href="{{ url_for('edit_movie', movie_id=movie[0]) }}">Edit details</a>
                            <form method="POST" action="{{ url_for('delete_movie', movie_id=movie[0]) }}"
                                  onsubmit="return confirm('Delete this movie?');">
                                <button class="delete" type="submit">Delete</button>
                            </form>
                        </div>
                        </div>
                    </article>
                {% endfor %}
            </section>
        {% else %}
            {% if search_term %}
                <div class="empty">No movies match your search. Try another title.</div>
            {% elif status_filter %}
                <div class="empty">No movies match the selected viewing status.</div>
            {% else %}
                <div class="empty">Your watchlist is empty for now. Add your first movie above!</div>
            {% endif %}
        {% endif %}
    </main>
    <footer>MovieWatch · Made for movie lovers</footer>
</body>
</html>
"""

EDIT_PAGE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Edit Movie | MovieWatch</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Outfit:wght@500;600;700&display=swap" rel="stylesheet">
    <style>
        * { box-sizing: border-box; }
        body { margin: 0; min-height: 100vh; padding: 35px 18px; color: #f7f2fa;
               background: #100e14; font-family: 'DM Sans', Arial, sans-serif; }
        .panel { max-width: 560px; margin: 45px auto; padding: 30px; border: 1px solid #37303f;
                 border-radius: 18px; background: #1b1822; }
        h1 { margin-top: 0; font: 700 30px 'Outfit', sans-serif; }
        p { color: #aaa1b3; }
        label { display: block; margin: 17px 0 7px; font-size: 13px; font-weight: 600; }
        input, select { width: 100%; padding: 12px; border: 1px solid #494151; border-radius: 9px;
                        color: #f7f2fa; background: #131119; font: inherit; }
        button { margin-top: 22px; padding: 12px 18px; border: 0; border-radius: 9px;
                 color: #24131d; background: #f06aa8; font-weight: 700; cursor: pointer; }
        a { display: inline-block; margin-top: 18px; color: #ff91c2; text-decoration: none; }
        .message { color: #ffc2dc; }
    </style>
</head>
<body>
    <main class="panel">
        <h1>Edit movie</h1>
        <p>Update the details in your MovieWatch collection.</p>
        {% if message %}<p class="message">{{ message }}</p>{% endif %}
        <form method="POST">
            <label for="title">Movie title</label>
            <input id="title" name="title" value="{{ movie[1] }}" required maxlength="255">
            <label for="genre">Genre</label>
            <input id="genre" name="genre" value="{{ movie[2] }}" required maxlength="100">
            <label for="release_year">Release year</label>
            <input id="release_year" name="release_year" type="number" min="1888" max="2100" value="{{ movie[3] }}" required>
            <label for="viewing_status">Viewing status</label>
            <select id="viewing_status" name="viewing_status" required>
                <option value="Want to Watch" {% if movie[4] == "Want to Watch" %}selected{% endif %}>Want to Watch</option>
                <option value="Watched" {% if movie[4] == "Watched" %}selected{% endif %}>Watched</option>
            </select>
            <button type="submit">Save changes</button>
        </form>
        <a href="{{ url_for('home') }}">← Back to MovieWatch</a>
    </main>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        genre = request.form.get("genre", "").strip()
        year_text = request.form.get("release_year", "").strip()
        status = request.form.get("viewing_status", "Want to Watch")

        if not title or not genre or not year_text:
            message = "Please complete all movie fields."
        elif status not in ("Watched", "Want to Watch"):
            message = "Please select a valid viewing status."
        else:
            try:
                year = int(year_text)
                if year < 1888 or year > 2100:
                    message = "Please enter a valid release year."
                else:
                    connection = get_db_connection()
                    try:
                        cursor = connection.cursor()
                        cursor.execute(
                            """INSERT INTO movies
                               (title, genre, releaseYear, viewingStatus)
                               VALUES (%s, %s, %s, %s)""",
                            (title, genre, year, status),
                        )
                        connection.commit()
                        message = f"Successfully added: {title}"
                    finally:
                        cursor.close()
                        connection.close()
            except ValueError:
                message = "Please enter a valid release year."
            except mysql.connector.Error:
                app.logger.exception("Database insert failed")
                message = "Could not save the movie. Check the database connection."

    search_term = request.args.get("search", "").strip()
    status_filter = request.args.get("status", "").strip()

    # Only allow the two viewing-status values used by MovieWatch.
    if status_filter not in ("Watched", "Want to Watch"):
        status_filter = ""

    query = """SELECT movieID, title, genre, releaseYear, viewingStatus
               FROM movies"""
    conditions = []
    params = []

    if search_term:
        conditions.append("title LIKE %s")
        params.append(f"%{search_term}%")

    if status_filter:
        conditions.append("viewingStatus = %s")
        params.append(status_filter)

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    query += " ORDER BY movieID DESC"

    connection = get_db_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(query, tuple(params))
        movies = cursor.fetchall()
        movies = [movie + (POSTER_URLS.get(str(movie[1]).strip().lower()),) for movie in movies]
    finally:
        cursor.close()
        connection.close()

    return render_template_string(
        PAGE,
        message=message,
        movies=movies,
        search_term=search_term,
        status_filter=status_filter,
    )


@app.route("/update/<int:movie_id>", methods=["GET", "POST"])
def edit_movie(movie_id):
    connection = get_db_connection()
    try:
        cursor = connection.cursor()

        if request.method == "POST":
            title = request.form.get("title", "").strip()
            genre = request.form.get("genre", "").strip()
            year_text = request.form.get("release_year", "").strip()
            status = request.form.get("viewing_status", "")

            message = ""
            if not title or not genre or not year_text:
                message = "Please complete all fields."
            elif status not in ("Watched", "Want to Watch"):
                message = "Please select a valid viewing status."
            else:
                try:
                    year = int(year_text)
                    if year < 1888 or year > 2100:
                        message = "Please enter a valid release year."
                    else:
                        cursor.execute(
                            """UPDATE movies
                               SET title=%s, genre=%s, releaseYear=%s,
                                   viewingStatus=%s
                               WHERE movieID=%s""",
                            (title, genre, year, status, movie_id),
                        )
                        connection.commit()
                        return redirect(url_for("home"))
                except ValueError:
                    message = "Please enter a valid release year."

            cursor.execute(
                """SELECT movieID, title, genre, releaseYear, viewingStatus
                   FROM movies WHERE movieID=%s""",
                (movie_id,),
            )
            movie = cursor.fetchone()
            if movie is None:
                return "Movie not found.", 404
            return render_template_string(EDIT_PAGE, movie=movie, message=message)

        cursor.execute(
            """SELECT movieID, title, genre, releaseYear, viewingStatus
               FROM movies WHERE movieID=%s""",
            (movie_id,),
        )
        movie = cursor.fetchone()
        if movie is None:
            return "Movie not found.", 404

        return render_template_string(EDIT_PAGE, movie=movie, message="")
    finally:
        cursor.close()
        connection.close()


@app.route("/delete/<int:movie_id>", methods=["POST"])
def delete_movie(movie_id):
    connection = get_db_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM movies WHERE movieID=%s", (movie_id,))
        connection.commit()
    finally:
        cursor.close()
        connection.close()

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
