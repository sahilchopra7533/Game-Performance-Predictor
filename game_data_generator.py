# game_data_generator.py
import numpy as np
import pandas as pd

def generate_game_data(n_samples=5000, random_state=42):
    np.random.seed(random_state)
    
    # Features (in-game metrics)
    reaction_time = np.random.normal(250, 50, n_samples)  # milliseconds (lower is better)
    apm = np.random.normal(120, 40, n_samples)  # actions per minute (higher is better)
    hours_played = np.random.exponential(100, n_samples)  # total hours played
    ping = np.random.exponential(50, n_samples)  # latency in ms (lower is better)
    team_coordination = np.random.normal(5, 2, n_samples)  # score 1-10
    aim_accuracy = np.random.normal(45, 15, n_samples)  # percentage 0-100
    map_knowledge = np.random.normal(5, 2, n_samples)  # score 1-10
    equipment_quality = np.random.choice([0, 1, 2], n_samples, p=[0.3, 0.5, 0.2])  # 0=basic, 1=mid, 2=pro
    
    # Clamp values to realistic ranges
    reaction_time = np.clip(reaction_time, 100, 600)
    apm = np.clip(apm, 20, 300)
    hours_played = np.clip(hours_played, 0, 5000)
    ping = np.clip(ping, 0, 300)
    team_coordination = np.clip(team_coordination, 1, 10)
    aim_accuracy = np.clip(aim_accuracy, 0, 100)
    map_knowledge = np.clip(map_knowledge, 1, 10)
    
    # Target: win = 1 if performance score > threshold
    # Calculate performance score (higher = more likely to win)
    performance_score = (
        -0.01 * reaction_time +           # lower reaction time is better
        0.02 * apm +                      # higher APM is better
        0.0005 * hours_played +           # experience helps
        -0.02 * ping +                    # lower ping is better
        0.3 * team_coordination +         # teamwork matters
        0.04 * aim_accuracy +             # accuracy matters
        0.3 * map_knowledge +             # map knowledge helps
        0.5 * equipment_quality           # better gear helps
    )
    
    # Add random noise to make it realistic
    noise = np.random.normal(0, 1.5, n_samples)
    final_score = performance_score + noise
    
    # Logistic transform to get probability
    prob_win = 1 / (1 + np.exp(-(final_score - 10)))
    
    # Binary target
    win = (prob_win > 0.5).astype(int)
    
    # Add 8% label noise to make it realistic
    noise_idx = np.random.choice(n_samples, size=int(0.08*n_samples), replace=False)
    win[noise_idx] = 1 - win[noise_idx]
    
    df = pd.DataFrame({
        'reaction_time': reaction_time,
        'apm': apm,
        'hours_played': hours_played,
        'ping': ping,
        'team_coordination': team_coordination,
        'aim_accuracy': aim_accuracy,
        'map_knowledge': map_knowledge,
        'equipment_quality': equipment_quality,
        'win': win  # 1 = Win, 0 = Loss
    })
    
    return df

if __name__ == "__main__":
    df = generate_game_data()
    df.to_csv("game_data.csv", index=False)
    print(f"Saved game_data.csv with {len(df)} samples")
    print(f"Win rate: {df['win'].mean():.2%}")
    print("\nFirst 5 rows:")
    print(df.head())