from app.game import HangmanGame

def test_estado_inicial_do_jogo():
    game = HangmanGame("python")
    assert game.wrong_attempts == 0
    assert game.masked_word() == "______"

def test_letra_correta():
    game = HangmanGame("python")
    result = game.guess("p")

    assert result is True
    assert game.masked_word() == "p_____"

def test_letra_errada_incrementa_erro():
    game = HangmanGame("python")
    result = game.guess("x")

    assert result is False
    assert game.wrong_attempts == 1

def test_letra_repetida_nao_pune():
    game = HangmanGame("python")
    game.guess("x")
    game.guess("x")

    assert game.wrong_attempts == 1

def test_vitoria():
    game = HangmanGame("hi")
    game.guess("h")
    game.guess("i")

    assert game.is_won() is True

def test_derrota():
    game = HangmanGame("hi", max_attempts=1)
    game.guess("x")

    assert game.is_lost() is True
