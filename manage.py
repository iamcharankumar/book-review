"""
Run locally to add / edit / delete reviews:
    streamlit run manage.py
"""

import streamlit as st
import db

st.set_page_config(page_title="Manage Reviews", page_icon="⚙️")
db.init_db()

st.title("⚙️ Manage Book Reviews")
tab_add, tab_edit, tab_delete = st.tabs(["➕ Add", "✏️ Edit", "🗑️ Delete"])

# ── Add ──────────────────────────────────────────────────────────────────
with tab_add:
    with st.form("add_form", clear_on_submit=True):
        title = st.text_input("Book title *")
        author = st.text_input("Author *")
        rating = st.slider("Rating", 1, 5, 4)
        genre = st.text_input("Genre", placeholder="e.g. Fiction, Self-help, Biography")
        review_text = st.text_area("Your review *", height=200)
        date_read = st.text_input("Date read", placeholder="e.g. March 2026")
        cover_url = st.text_input(
            "Cover image URL", placeholder="Paste a URL to the book cover"
        )
        submitted = st.form_submit_button("Add review")
        if submitted:
            if not title or not author or not review_text:
                st.error("Title, author, and review text are required.")
            else:
                db.add_review(
                    title, author, rating, genre, review_text, date_read, cover_url
                )
                st.success(f'Added "{title}"!')

# ── Edit ─────────────────────────────────────────────────────────────────
with tab_edit:
    reviews = db.get_all()
    if not reviews:
        st.info("No reviews to edit.")
    else:
        options = {f"{r['id']}: {r['title']} — {r['author']}": r["id"] for r in reviews}
        choice = st.selectbox("Select review to edit", options.keys())
        rid = options[choice]
        r = db.get_one(rid)

        with st.form("edit_form"):
            title = st.text_input("Book title", value=r["title"])
            author = st.text_input("Author", value=r["author"])
            rating = st.slider("Rating", 1, 5, value=r["rating"])
            genre = st.text_input("Genre", value=r["genre"])
            review_text = st.text_area(
                "Your review", value=r["review_text"], height=200
            )
            date_read = st.text_input("Date read", value=r["date_read"])
            cover_url = st.text_input("Cover image URL", value=r["cover_url"])
            if st.form_submit_button("Save changes"):
                db.update_review(
                    rid, title, author, rating, genre, review_text, date_read, cover_url
                )
                st.success("Updated!")
                st.rerun()

# ── Delete ───────────────────────────────────────────────────────────────
with tab_delete:
    reviews = db.get_all()
    if not reviews:
        st.info("No reviews to delete.")
    else:
        options = {f"{r['id']}: {r['title']} — {r['author']}": r["id"] for r in reviews}
        choice = st.selectbox(
            "Select review to delete", options.keys(), key="del_select"
        )
        rid = options[choice]
        if st.button("🗑️ Delete this review", type="primary"):
            db.delete_review(rid)
            st.success("Deleted.")
            st.rerun()
