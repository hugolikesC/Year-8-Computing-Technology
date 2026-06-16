import random

# list of words for the game
word = [
    "apple", "banana", "grape", "lemon", "peach",
    "cat", "dog", "bird", "fish", "frog",
    "sun", "moon", "cloud", "rain", "star",
    "book", "chair", "table", "lamp", "door"
      ]


def scramble(word):
    # puts the letters in a random order
    # also makes sure it doesnt come out the same as the original word
    letters = list(word)
    shuffled = letters[:]
    random.shuffle(shuffled)

    # keep shuffling if it comes out the same
    count = 0
    while "".join(shuffled) == word:
        random.shuffle(shuffled)
        count += 1
        if count > 20:  # just incase it gets stuck
            break

    return "".join(shuffled)


def show_banner():
    print()
    print("=" * 38)
    print("        word scramble game")
    print("=" * 38)
    print("  unscramble the word to get a point")
    print("  type  skip  to skip     (costs 1)")
    print("  type  quit  to stop playing")
    print("=" * 38)
    print()


def play_game():
    show_banner()

    # ask how many rounds the super sigma player wants
    while True:
        try:
            num_rounds = int(input("how many words do you want? (1 to 20): "))
            if num_rounds >= 1 and num_rounds <= 20:
                break
            else:
                print("please pick a number between 1 and 20")
        except:
            print("thats not a number, try again")

    print()

    # pick random words from the list
    chosen_words = random.sample(word, num_rounds)

    score = 0
    round_num = 0

    for words in chosen_words:
        round_num = round_num + 1
        scrambled = scramble(word)
        print(f"round {round_num} of {num_rounds}  |  score: {score}")
        print("-" * 38)
        print(f"  scrambled:  {scrambled.upper()}")
        print(f"  ({len(word)} letters)")
        print()

        # keep looping until they get it right or skip/quit
        while True:
            answer = input("your guess --> ").strip().lower()

            if answer == "quit":
                print()
                print(f"you quit! your final score was {score}/{num_rounds}")
                return  # just exit the whole function o-o

            elif answer == "skip":
                score = score - 1
                print(f"  the word was: {word}")
                print(f"  -1 point, score is now {score}")
                print()
                break

            elif answer == word:
                score = score + 1
                print(f"  nice one!! +1 point :)")
                print()
                break

            else:
                print("  nope, try again!")
                print()

    # show results at the end
    print("=" * 38)
    print("           game over")
    print("=" * 38)
    print(f"  you got {score} out of {num_rounds}")
    print()

    # different messages depending on how well they did
    percentage = score / num_rounds

    if score == num_rounds:
        print("  wow perfect score!! insane!!")
    elif percentage >= 0.7:
        print("  really good job, well done!!")
    elif percentage >= 0.4:
        print("  not bad, keep practising!")
    else:
        print("  better luck next time :)")

    print("=" * 38)
    print()


# this bit runs the game and asks if they want to play again
play_game()

while True:
    again = input("play again? (yes/no): ").lower()
    if again == "yes" or again == "y":
        play_game()
    else:
        print("thanks for playing, bye!!!")
        break
