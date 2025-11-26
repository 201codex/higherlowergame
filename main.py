import random
import art
import game_data
print(art.logo)

def format_account(account):
    return f"{account['name']}, a {account['description']}, from {account['country']}."

def get_random_account():
    return random.choice(game_data.data)

def higher_lower():
    score = 0
    game_should_continue = True
    account_b = get_random_account()

    while game_should_continue:
        account_a = account_b
        account_b = get_random_account()
        while account_a == account_b:
            account_b = get_random_account()

        print(f"\nCompare: {format_account(account_a)}")
        print(art.vs)
        print(f"Against: {format_account(account_b)}")

        guess = input("Who has more followers? Type 'A' or 'B': ").lower()

        a_followers = account_a["follower_count"]
        b_followers = account_b["follower_count"]

        is_correct = (a_followers > b_followers and guess == "a") or (b_followers > a_followers and guess == "b")

        if is_correct:
            score += 1
            print(f"You're right! Current score: {score}.")
        else:
            game_should_continue = False
            print(f"Sorry, that's wrong. Final score: {score}")


higher_lower()
