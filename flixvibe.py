import random

movie_db = [
    {"title": "The Hangover", "genres": ["Comedy"]},
    {"title": "Superbad", "genres": ["Comedy"]},
    {"title": "Step Brothers", "genres": ["Comedy"]},
    {"title": "Paddington 2", "genres": ["Comedy", "Adventure"]},
    {"title": "Game Night", "genres": ["Comedy", "Action"]},
    {"title": "John Wick", "genres": ["Action"]},
    {"title": "Mad Max: Fury Road", "genres": ["Action", "Adventure"]},
    {"title": "The Dark Knight", "genres": ["Action", "Thriller"]},
    {"title": "Gladiator", "genres": ["Action", "Drama"]},
    {"title": "Top Gun: Maverick", "genres": ["Action", "Adventure"]},
    {"title": "Inception", "genres": ["Sci-Fi", "Thriller"]},
    {"title": "Interstellar", "genres": ["Sci-Fi", "Drama"]},
    {"title": "The Matrix", "genres": ["Sci-Fi", "Action"]},
    {"title": "Arrival", "genres": ["Sci-Fi", "Drama"]},
    {"title": "Blade Runner 2049", "genres": ["Sci-Fi", "Thriller"]},
    {"title": "Se7en", "genres": ["Thriller", "Drama"]},
    {"title": "Gone Girl", "genres": ["Thriller", "Drama"]},
    {"title": "Parasite", "genres": ["Thriller", "Drama"]},
    {"title": "The Silence of the Lambs", "genres": ["Thriller"]},
    {"title": "Shutter Island", "genres": ["Thriller", "Sci-Fi"]},
    {"title": "The Shawshank Redemption", "genres": ["Drama"]},
    {"title": "Forrest Gump", "genres": ["Drama", "Comedy"]},
    {"title": "Coco", "genres": ["Adventure", "Comedy"]},
    {"title": "Dune", "genres": ["Sci-Fi", "Adventure"]},
    {"title": "Whiplash", "genres": ["Drama", "Thriller"]},
    {"title": "Joker", "genres": ["Drama", "Thriller"]},
    {"title": "Soul", "genres": ["Adventure", "Comedy", "Drama"]},
    {"title": "The Menu", "genres": ["Thriller", "Comedy"]}
]

def get_valid_score(prompt):
    while True:
        try:
            score = int(input(prompt))
            if 1 <= score <= 5:
                return score
            print("Masukkan angka 1–5.")
        except ValueError:
            print("Input harus berupa angka.")

def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input tidak boleh kosong!")

def run_app():
    print("\n=== WELCOME TO FLIXVIBE ===")

    # Registrasi
    username = get_non_empty_input("Username: ")
    email = get_non_empty_input("Email: ")
    password = get_non_empty_input("Password: ")

    print(f"\nHello, {username} 👋")

    if input("Gunakan Quick Pick Suggestion? (yes/no): ").lower() != "yes":
        print("Aplikasi dihentikan.")
        return

    mood_map = {
        "1": ["Comedy", "Drama"],           # Relaxed
        "2": ["Action", "Adventure"],       # Enthusiasm
        "3": ["Comedy", "Adventure"],       # Joyful
        "4": ["Thriller", "Sci-Fi", "Drama"]# Focused
    }

    while True:
        print("\nMood Hari Ini:")
        print("1. Relaxed\n2. Enthusiasm\n3. Joyful\n4. Focused")
        mood = input("Pilih (1-4): ")
        if mood in mood_map:
            break
        print("Pilihan tidak valid.")

    selected_mood_genres = mood_map[mood]

    print("\n--- PERSONALITY CHECK (OCEAN) ---")
    scores = {
        "Openness": get_valid_score("Openness: "),
        "Conscientiousness": get_valid_score("Conscientiousness: "),
        "Extraversion": get_valid_score("Extraversion: "),
        "Agreeableness": get_valid_score("Agreeableness: "),
        "Neuroticism": get_valid_score("Neuroticism: ")
    }

    dominant_trait = max(scores, key=scores.get)

    trait_to_genre = {
        "Openness": ["Sci-Fi", "Adventure"],
        "Conscientiousness": ["Thriller", "Action"],
        "Extraversion": ["Comedy"],
        "Agreeableness": ["Drama"],
        "Neuroticism": ["Drama", "Thriller"]
    }

    target_genres = set(selected_mood_genres + trait_to_genre[dominant_trait])

    recommended_pool = [
        m for m in movie_db if target_genres.intersection(m["genres"])
    ]

    if len(recommended_pool) < 6:
        recommended_pool = movie_db.copy()

    final_picks = random.sample(recommended_pool, 6)

    print("\n" + "="*45)
    print(f"Dominan Kepribadian: {dominant_trait}")
    print("Genre Favorit:", ", ".join(target_genres))
    print("="*45)

    print("\n🎬 TOP PICKS")
    for i, m in enumerate(final_picks[:3], 1):
        print(f"{i}. {m['title']} ({', '.join(m['genres'])})")

    print("\n🎞 ALTERNATIVE PICKS")
    for i, m in enumerate(final_picks[3:], 4):
        print(f"{i}. {m['title']} ({', '.join(m['genres'])})")

    print("\n✨ Selamat menonton!")

if __name__ == "__main__":
    run_app()