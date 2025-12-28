class HangmanGame:
    def __init__(self, secret_word: str, max_attempts: int = 6):
        self.secret_word = secret_word.lower()
        self.max_attempts = max_attempts
        self.guessed_letters: set[str] = set() 
        self.wrong_attempts = 0

    def guess(self, letter : str) -> bool:
        letter =letter.lower()

        if not letter.isalpha() or len(letter) != 1:
           return False
        if letter in self.guessed_letters:
            return False 
        self.guessed_letters.add(letter)
        if letter not in self.secret_word:
            self.wrong_attempts += 1
            return False
        return True
    
    def masked_word(self) ->str:
        return "".join(
            letter if letter in self.guessed_letters else "_"
            for letter in self.secret_word
        )
    def is_won(self) -> bool:
        return "_" not in self.masked_word()
    
    def is_lost(self) -> bool:
        return self.wrong_attempts >= self.max_attempts