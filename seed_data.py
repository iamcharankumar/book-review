"""Run once to populate sample data:  python seed_data.py"""

import db

db.init_db()

samples = [
    {
        "title": "Atomic Habits",
        "author": "James Clear",
        "rating": 5,
        "genre": "Self-help",
        "review_text": (
            "A masterclass in habit formation. Clear breaks down the science of tiny changes "
            "into an actionable framework — cue, craving, response, reward. The examples are "
            "relatable and the writing is crisp. A must-read for anyone who wants to build "
            "better systems instead of chasing goals."
        ),
        "date_read": "January 2025",
        "cover_url": "<https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1655988385i/40121378.jpg>",
    },
    {
        "title": "The Metamorphosis",
        "author": "Franz Kafka",
        "rating": 4,
        "genre": "Fiction",
        "review_text": (
            "Kafka's bizarre tale of Gregor Samsa waking up as a giant insect is both "
            "darkly funny and deeply unsettling. Beneath the absurdity lies a sharp "
            "commentary on alienation, family duty, and the fragility of identity. "
            "Short but profoundly haunting."
        ),
        "date_read": "March 2025",
        "cover_url": "<https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1646157391i/485894.jpg>",
    },
    {
        "title": "Sapiens: A Brief History of Humankind",
        "author": "Yuval Noah Harari",
        "rating": 5,
        "genre": "Non-fiction",
        "review_text": (
            "Harari takes you on a sweeping journey from the Stone Age to Silicon Valley. "
            "His ability to connect biology, history, and economics into one coherent "
            "narrative is remarkable. Some claims are debatable, but the book forces you "
            "to rethink everything you know about human civilization."
        ),
        "date_read": "June 2025",
        "cover_url": "<https://images-na.ssl-images-amazon.com/images/S/compressed.photo.goodreads.com/books/1703329310i/23692271.jpg>",
    },
]

for s in samples:
    db.add_review(**s)

print(f"Seeded {len(samples)} reviews.")
