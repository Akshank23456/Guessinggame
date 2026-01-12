import random
import os
from colorama import Fore, Style, init


init(autoreset=True)



def get_saved_record():
    """Retrieves the lowest number of attempts from highscore.txt."""
    if not os.path.exists("highscore.txt"):
        return float('inf')  
        
    with open("highscore.txt", "r") as file:
        try:
            return int(file.read())
        except ValueError:
            return float('inf')

def update_saved_record(new_score):
    """Overwrites the highscore.txt file with a new best score."""
    with open("highscore.txt", "w") as file:
        file.write(str(new_score))

# --- GAME MECHANICS ---

def configure_difficulty():
    """Asks user for difficulty and returns (max_number, total_lives)."""
    print(f"Difficulty: {Fore.GREEN}1 (Easy){Style.RESET_ALL} | "
          f"{Fore.YELLOW}2 (Med){Style.RESET_ALL} | "
          f"{Fore.RED}3 (Hard)")
    
    choice = input("Select (1-3): ")
    
    # dictionary maps Choice -> (Range, Lives)
    levels = {
        "1": (50, 10), 
        "2": (100, 7), 
        "3": (500, 5)
    }
    
    return levels.get(choice, (100, 7))

def run_single_game_round():
    """Main logic for one attempt"""
    best_record = get_saved_record()
    
    print(Fore.CYAN + Style.BRIGHT + "\n" + "="*30)
    print(Fore.CYAN + Style.BRIGHT + "   ULTIMATE GUESSING GAME")
    print(Fore.CYAN + Style.BRIGHT + "="*30)

    if best_record != float('inf'):
        print(Fore.YELLOW + f"⭐ Personal Best: {best_record} attempts")

    # Setup the round
    max_range, lives_left = configure_difficulty()
    target_number = random.randint(1, max_range)
    attempts_counting_up = 0

    print(f"\nI'm thinking of a number between 1 and {max_range}.")

    # Core Guessing Loop
    while lives_left > 0:
        try:
            prompt = f"\n{Fore.CYAN}[Lives: {lives_left}]{Style.RESET_ALL} Guess: "
            user_guess = int(input(prompt))
            
            attempts_counting_up += 1
            lives_left -= 1

            if user_guess == target_number:
                print(Fore.GREEN + Style.BRIGHT + f"🎉 WINNER! You found it in {attempts_counting_up} tries.")
                
                if attempts_counting_up < best_record:
                    print(Fore.MAGENTA + "🏆 NEW HIGH SCORE!")
                    update_saved_record(attempts_counting_up)
                return # Round ends successfully

            elif user_guess < target_number:
                print(Fore.BLUE + "Too low! ↓")
            else:
                print(Fore.RED + "Too high! ↑")

        except ValueError:
            print(Fore.RED + "⚠️ Invalid input. Please enter a whole number.")

    print(Fore.RED + f"\n💀 out of lives! The number was: {target_number}")



def start_application():
    #play again loop
    while True:
        run_single_game_round()
        
        print("\n" + "-"*30)
        user_choice = input(f"Play another round? ({Fore.GREEN}y{Style.RESET_ALL}/{Fore.RED}n{Style.RESET_ALL}): ").lower()
        
        if user_choice != 'y':
            print(Fore.CYAN + "\nThanks for playing! See you next time! 👋")
            break

if __name__ == "__main__":
    start_application()