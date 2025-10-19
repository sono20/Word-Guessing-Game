import random

word_bank = ['fork', 'dog', 'mom', 'cat', 'book', 'car', 'tree', 'house', 'phone', 'computer']
chosen_word = random.choice(word_bank)
guessed_word = ['_'] * len(chosen_word)
attempts = 5
while attempts > 0:
    print('\nCurrent word:' + ' '.join(guessed_word))
    guess = input('Guess a letter: ').lower()
    if guess in chosen_word:
        for i in range(len(chosen_word)):
            if chosen_word[i] == guess:
                guessed_word[i] = guess
        print('Great guess!')
    else:
        attempts -= 1
        print('Wrong guess! Attempts left: ' + str(attempts))
    if '_' not in guessed_word:
        print('\nCongratulations !! You guessed the word: ' + chosen_word)
        break

    if attempts == 0 and '_' in guessed_word:
        print('\nYou\'ve run out of attempts! The word was: ' + chosen_word)

