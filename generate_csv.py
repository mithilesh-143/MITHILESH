import numpy as np
import pandas as pd
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

n = 300
games = ['quiz', 'quick_math', 'memory', 'wordle']
genders = ['Male', 'Female', 'Other']
game_labels = {
    'quiz': 'Quiz Master',
    'quick_math': 'Quick Math',
    'memory': 'Memory Match',
    'wordle': 'Word Guesser'
}

usernames = [f"player_{i:03d}" for i in range(1, 101)]

rows = []
start_date = datetime(2025, 1, 1)

for i in range(1, n + 1):
    username = random.choice(usernames)
    game_type = random.choice(games)
    gender = random.choice(genders)

    # Age between 13 and 45
    age = random.randint(13, 45)
    dob = datetime(2025 - age, random.randint(1, 12), random.randint(1, 28)).strftime('%Y-%m-%d')

    # Played date
    played_at = (start_date + timedelta(days=random.randint(0, 365))).strftime('%Y-%m-%d %H:%M:%S')

    # Score depends on game
    if game_type == 'quiz':
        score = random.randint(0, 10)            # 0-10 questions
    elif game_type == 'quick_math':
        score = random.randint(0, 20)            # problems solved
    elif game_type == 'memory':
        score = random.randint(0, 16)            # pairs matched
    else:  # wordle
        score = random.randint(0, 6)             # guesses used (lower = better, but we store score as correctness)

    # Session duration in seconds (30s to 10 min)
    duration_seconds = random.randint(30, 600)

    # Completed or abandoned
    completed = 1 if random.random() > 0.2 else 0

    # Skill level derived from score
    if game_type == 'quiz':
        max_s = 10
    elif game_type == 'quick_math':
        max_s = 20
    elif game_type == 'memory':
        max_s = 16
    else:
        max_s = 6

    score_pct = score / max_s * 100
    if score_pct >= 80:
        performance = 'Expert'
    elif score_pct >= 60:
        performance = 'Intermediate'
    elif score_pct >= 40:
        performance = 'Beginner'
    else:
        performance = 'Novice'

    rows.append({
        'session_id': i,
        'username': username,
        'gender': gender,
        'dob': dob,
        'age': age,
        'game_type': game_type,
        'game_name': game_labels[game_type],
        'score': score,
        'score_pct': round(score_pct, 2),
        'duration_seconds': duration_seconds,
        'completed': completed,
        'played_at': played_at,
        'performance_level': performance
    })

df = pd.DataFrame(rows)
df.to_csv('/home/claude/quickplay_data.csv', index=False)
print(f"CSV created with {len(df)} rows")
print(df.head())
print(df.dtypes)
