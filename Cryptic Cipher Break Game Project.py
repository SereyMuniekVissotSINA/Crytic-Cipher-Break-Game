"""
Project: "Cryptic Cipher Breaker"
Concept: The user is a secret agent who has intercepted a series of encrypted messages.
They don't know the cipher (the method of encryption). The program will present them with a coded message and a list of
tools (functions using lists and dictionaries) to help them crack the code through trial and error.

You can look through README.md file for Instruction on How to play Cryptic Cipher Breaker.
"""


logo = r"""
_________                        __  .__         _________ .__    .__                      __________                        __    
\_   ___ \_______ ___.__._______/  |_|__| ____   \_   ___ \|  |__ |__|_____   ___________  \______   \_______   ____ _____  |  | __
/    \  \/\_  __ <   |  |\____ \   __\  |/ ___\  /    \  \/|  |  \|  \____ \_/ __ \_  __ \  |    |  _/\_  __ \_/ __ \\__  \ |  |/ /
\     \____|  | \/\___  ||  |_> >  | |  \  \___  \     \___|   Y  \  |  |_> >  ___/|  | \/  |    |   \ |  | \/\  ___/ / __ \|    < 
 \______  /|__|   / ____||   __/|__| |__|\___  >  \______  /___|  /__|   __/ \___  >__|     |______  / |__|    \___  >____  /__|_ \
        \/        \/     |__|                \/          \/     \/   |__|        \/                \/              \/     \/     \/
"""

cipher_key = {
    'A': 'Z', 'B': 'Y', 'C': 'X', 'D': 'W', 'E': 'V', 'F': 'U', 'G': 'T', 'H': 'S',
    'I': 'R', 'J': 'Q', 'K': 'P', 'L': 'O', 'M': 'N', 'N': 'M', 'O': 'L', 'P': 'K',
    'Q': 'J', 'R': 'I', 'S': 'H', 'T': 'G', 'U': 'F', 'V': 'E', 'W': 'D', 'X': 'C',
    'Y': 'B', 'Z': 'A', ' ': ' '
}

# A list of words to choose from for the message
word_list = ["SECRET BASE", "MEET AT DAWN", "THE EAGLE HAS LANDED", "ABORT MISSION", "PACKAGE ACQUIRED"]

def encode_message(message, key):
    encodeMessageList = []
    for ch in message:
        encodeMessageList.append(key.get(ch.upper(), ch))
    return ''.join(encodeMessageList)


def main():
    import random
    originalMessage = random.choice(word_list)
    encodedMessage= encode_message(originalMessage, cipher_key)
    userAttempts = 0
    maxAttempts = 5
    isSolved = False

    print(logo)
    print("🔐 Welcome, Agent. We've intercepted an encoded message.")
    print(f"Encoded Message: {encodedMessage}")
    print("\nYou have access to the following tools:")
    while userAttempts < maxAttempts and not isSolved:
        print("\n--- Tools ---")
        print("1. Frequency Analyzer (See most common letters)")
        print("2. Try a Substitution (Swap two letters)")
        print("3. Guess the Full Message")
        print("4. I give up! Show me the answer.")
        userChoice = input("\nSelect a tool (1-4): ")
        if userChoice == "1":
            countLetters = {}
            for ch in originalMessage:
                if ch.isalpha():
                    countLetters[ch] = countLetters.get(ch, 0) + 1
            sort_letter = sorted(countLetters.items(), key=lambda x:x[1], reverse=True)
            print("\n Frequency Analysis: ")
            for letter, count in sort_letter[:5]:
                print(f" '{letter}': appears {count} times'")
        elif userChoice == "2":
            decodeAttempt = input("Enter the letter to replace (e.g., 'Z': ").upper()
            replace = input(f"Enter what you think '{decodeAttempt}' should be (e.g., 'A': ").upper()
            newDisplay = []
            for ch in encodedMessage:
                if ch == decodeAttempt:
                    newDisplay.append(f"[{replace}]")
                else:
                    newDisplay.append(ch)
            print("\nWith your substitution:")
            print(''.join(newDisplay))
        elif userChoice == "3":
            userGuess = input("Enter your full guess: ").upper()
            userAttempts += 1
            if userGuess == originalMessage:
                print(f"You solved the secret base. The original message: {originalMessage}.")
                isSolved = True
            else:
                print("\nIncorrect. The message remain a mystery.")
                print(f"You have {maxAttempts - userAttempts} more attempts remaining.")
        elif userChoice == "4":
            print(f"The message was {originalMessage}.")
            break
        else:
            print("\nInvalid input. Please try again by selecting an option (1-4).")
    if not isSolved and userAttempts >= maxAttempts:
        print(f"\n Oh no!!! Mission Failed. The message was: '{originalMessage}'")
        print("Better luck next time, Agent.")



# Run the game
if __name__ == "__main__":
    main()