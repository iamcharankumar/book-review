import os
import streamlit as st
import db

# ── Page config ──────────────────────────────────────────────────────────
st.set_page_config(page_title="Charan's Book Reviews", page_icon="📚", layout="wide")
db.init_db()

# ── CSS ──────────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('<https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Inter:wght@300;400;500&display=swap>');

    /* ---- globals ---- */
    .block-container {max-width:1100px; padding-top:2rem;}
    h1,h2,h3 {font-family:'Playfair Display',serif !important;}

    /* ---- profile card ---- */
    .profile-card {
        text-align:center; padding:1.5rem 1rem;
        border-radius:16px; margin-bottom:1rem;
    }
    .profile-card img {
        width:130px; height:130px; border-radius:50%;
        object-fit:cover; border:3px solid #8B2252;
    }
    .profile-card h3 {margin:.6rem 0 .2rem; font-size:1.25rem;}
    .profile-card p  {font-size:.85rem; opacity:.8; margin:0;}

    /* ---- stat pills ---- */
    .stat-row {display:flex; justify-content:center; gap:.6rem; margin-top:.8rem; flex-wrap:wrap;}
    .stat-pill {
        background:#8B2252; color:#fff; border-radius:20px;
        padding:4px 14px; font-size:.78rem; font-family:'Inter',sans-serif;
    }

    /* ---- review card ---- */
    .review-card {
        background:#FFFDF7; border:1px solid #E8DCC8; border-radius:14px;
        padding:1.4rem; margin-bottom:1.2rem;
        transition: box-shadow .2s;
    }
    .review-card:hover {box-shadow:0 4px 20px rgba(139,34,82,.12);}
    .review-card h4 {
        font-family:'Playfair Display',serif; margin:0 0 .2rem;
        font-size:1.15rem; color:#3E2723;
    }
    .review-card .meta {
        font-size:.82rem; color:#8B6F5E; margin-bottom:.6rem;
        font-family:'Inter',sans-serif;
    }
    .review-card .body {
        font-size:.92rem; line-height:1.65; color:#4E342E;
        font-family:'Inter',sans-serif;
    }
    .stars {color:#C9A959; font-size:1.1rem; letter-spacing:2px;}

    /* ---- genre tag ---- */
    .genre-tag {
        display:inline-block; background:#F5E6CA; color:#8B2252;
        border-radius:12px; padding:2px 10px; font-size:.75rem;
        font-family:'Inter',sans-serif; margin-left:6px;
    }

    /* ---- hero ---- */
    .hero {text-align:center; padding:1rem 0 .5rem;}
    .hero h1 {font-size:2.4rem; color:#8B2252; margin-bottom:.2rem;}
    .hero p  {font-size:1rem; color:#8B6F5E; margin-top:0;}
    </style>
    """,
    unsafe_allow_html=True,
)


# ── Helpers ──────────────────────────────────────────────────────────────
def stars_html(rating: int) -> str:
    return '<span class="stars">' + "★" * rating + "☆" * (5 - rating) + "</span>"


def render_card(r):
    genre_tag = f'<span class="genre-tag">{r["genre"]}</span>' if r["genre"] else ""
    date_part = f' · Read {r["date_read"]}' if r["date_read"] else ""
    st.markdown(
        f"""
        <div class="review-card">
            <h4>{r["title"]} {genre_tag}</h4>
            <div class="meta">by {r["author"]}{date_part}</div>
            {stars_html(r["rating"])}
            <div class="body">{r["review_text"]}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ── Sidebar ──────────────────────────────────────────────────────────────
with st.sidebar:
    photo_path = "assets/photo.jpg"
    if not os.path.exists(photo_path):
        photo_path = "assets/photo.png"

    if os.path.exists(photo_path):
        st.image(photo_path, width=150)

    st.markdown(
        """
        <div class="profile-card">
            <h3>Charan Kumar</h3>
            <p>Avid reader · Book reviewer<br/>Goodreads & Amazon reviewer</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    total = db.count()
    st.markdown(
        f'<div class="stat-row">'
        f'<span class="stat-pill">📖 {total} reviews</span>'
        f"</div>",
        unsafe_allow_html=True,
    )

    st.markdown("---")

    # Genre filter
    genres = db.get_genres()
    if genres:
        selected_genre = st.selectbox("Filter by genre", ["All"] + genres)
    else:
        selected_genre = "All"

# ── Main area ────────────────────────────────────────────────────────────
st.markdown(
    '<div class="hero"><h1>📚 Book Reviews</h1>'
    "<p>Honest reviews from a passionate reader</p></div>",
    unsafe_allow_html=True,
)

# Search bar
query = st.text_input(
    "🔍 Search by title, author, genre, or keyword",
    placeholder="e.g. Atomic Habits, Kafka, self-help…",
)

# Fetch reviews
if query:
    reviews = db.search(query)
    st.caption(f'{len(reviews)} result{"s" if len(reviews)!=1 else ""} for "{query}"')
elif selected_genre and selected_genre != "All":
    reviews = db.get_by_genre(selected_genre)
    st.caption(
        f"Showing {len(reviews)} review{'s' if len(reviews)!=1 else ''} in {selected_genre}"
    )
else:
    reviews = db.get_all()

if not reviews:
    st.info("No reviews found. Check back soon!")
else:
    # Two-column layout with cover images
    for r in reviews:
        col_img, col_text = st.columns([1, 3])
        with col_img:
            if r["cover_url"]:
                st.markdown(
                    f'<img src="{r["cover_url"]}" width="140" '
                    f'style="border-radius:8px;" alt="{r["title"]}">',
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    '<div style="width:140px;height:200px;background:#E8DCC8;'
                    "border-radius:8px;display:flex;align-items:center;"
                    'justify-content:center;color:#8B6F5E;font-size:2rem;">📖</div>',
                    unsafe_allow_html=True,
                )
        with col_text:
            render_card(r)
