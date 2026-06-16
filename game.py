import random
import os

movies = [
    {"title": "Avengers: Endgame", "collection": 3571, "hint": "Highest grossing MCU film"},
    {"title": "Pathaan", "collection": 1050, "hint": "SRK comeback film 2023"},
    {"title": "Jawan", "collection": 1160, "hint": "SRK double role with Atlee"},
    {"title": "Animal", "collection": 900, "hint": "Ranbir Kapoor + Sandeep Reddy Vanga"},
    {"title": "Gadar 2", "collection": 686, "hint": "Tara Singh returns"},
    {"title": "Dangal", "collection": 2070, "hint": "Aamir Khan wrestling film"},
    {"title": "RRR", "collection": 1236, "hint": "Naatu Naatu Oscar winner"},
    {"title": "KGF Chapter 2", "collection": 1210, "hint": "Rocky Bhai Yash"}
]

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def play_game():
    score = 0
    rounds = 5
    used_movies = []
    
    print("=== BOX OFFICE GUESSING GAME ===")
    print("Guess the worldwide box office in crores ₹")
    print("You get points based on how close you are!\n")
    
    for round_num in range(1, rounds + 1):
        movie = random.choice([m for m in movies if m not in used_movies])
        used_movies.append(movie)
        
        clear_screen()
        print(f"Round {round_num}/{rounds}  |  Score: {score}")
        print("-" * 35)
        print(f"Movie: {movie['title']}")
        print(f"Hint: {movie['hint']}")
        
        try:
            guess = int(input("\nYour guess in crores ₹: "))
        except ValueError:
            print("Enter a number only. 0 points this round.")
            input("Press Enter to continue...")
            continue
            
        actual = movie['collection']
        diff = abs(guess - actual)
        
        if diff == 0:
            round_score = 100
            print(f"PERFECT! Exact match: ₹{actual} cr")
        elif diff <= 50:
            round_score = 80
            print(f"Very close! Actual: ₹{actual} cr")
        elif diff <= 100:
            round_score = 60
            print(f"Close! Actual: ₹{actual} cr")
        elif diff <= 200:
            round_score = 40
            print(f"Not bad. Actual: ₹{actual} cr")
        else:
            round_score = 10
            print(f"Way off. Actual: ₹{actual} cr")
            
        score += round_score
        print(f"Points this round: {round_score}")
        input("\nPress Enter for next round...")
    
    clear_screen()
    print("=== GAME OVER ===")
    print(f"Final Score: {score}/{rounds * 100}")
    
    if score >= 400:
        print("Box Office King! You know your films 🎬")
    elif score >= 250:
        print("Solid! You're a film buff 🍿")
    else:
        print("Watch more movies 😄")
    
    return score

if __name__ == "__main__":
    while True:
        play_game()
        again = input("\nPlay again? y/n: ").lower()
        if again != 'y':
            print("Thanks for playing!")
            break