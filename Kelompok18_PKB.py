
"""
Kelompok: Kelompok 18
Anggota:
1. M. Fajar Bangsawan - 250713279
2. Michelle Valencia Susanto Njo - 250713629

"""

import time
from easyAI import TwoPlayerGame, Human_Player, AI_Player, Negamax, SSS


ROWS = 6
COLS = 7

EMPTY = "."
COLUMNS = "ABCDEFG"

WIN_SCORE = 1000

DIFFICULTY = {
    "1": ("Mudah", 2),
    "2": ("Sedang", 4),
    "3": ("Sulit", 6)
}

COLUMN_ORDER = [3, 2, 4, 1, 5, 0, 6]

DIRECTIONS = [
    (0, 1),
    (1, 0),
    (1, 1),
    (1, -1)
]


class ConnectFour(TwoPlayerGame):

    def __init__(self, players):

        self.players = players
        self.board = [
            [EMPTY for col in range(COLS)]
            for row in range(ROWS)
        ]
        self.current_player = 1

    @property
    def player_symbol(self):
        return str(self.current_player)

    def possible_moves(self):

        moves = []

        for col in COLUMN_ORDER:
            if self.board[0][col] == EMPTY:
                moves.append(COLUMNS[col])

        return moves

    def make_move(self, move):

        col = COLUMNS.index(move)

        for row in range(ROWS - 1, -1, -1):

            if self.board[row][col] == EMPTY:
                self.board[row][col] = self.player_symbol
                break

    def has_four(self, player):

        for row in range(ROWS):
            for col in range(COLS):

                if self.board[row][col] != player:
                    continue

                for row_step, col_step in DIRECTIONS:

                    count = 1

                    for step in range(1, 4):

                        r = row + row_step * step
                        c = col + col_step * step

                        if r < 0 or r >= ROWS or c < 0 or c >= COLS:
                            break

                        if self.board[r][c] != player:
                            break

                        count += 1

                    if count == 4:
                        return True

        return False

    def winner(self):

        if self.has_four("1"):
            return 1

        if self.has_four("2"):
            return 2

        return 0

    def is_over(self):

        if self.winner() != 0:
            return True

        for col in range(COLS):
            if self.board[0][col] == EMPTY:
                return False

        return True

    def lose(self):

        return (
            self.is_over()
            and self.winner() != 0
            and self.winner() != self.current_player
        )

    def scoring(self):

        player = self.player_symbol
        opponent = "2" if player == "1" else "1"

        if self.is_over():

            result = self.winner()

            if result == 0:
                return 0

            if result == self.current_player:
                return WIN_SCORE

            return -WIN_SCORE

        score = 0

        for row in range(ROWS):

            if self.board[row][3] == player:
                score += 3

            elif self.board[row][3] == opponent:
                score -= 3

        for row in range(ROWS):
            for col in range(COLS):

                for row_step, col_step in DIRECTIONS:

                    end_row = row + row_step * 3
                    end_col = col + col_step * 3

                    if not (0 <= end_row < ROWS):
                        continue

                    if not (0 <= end_col < COLS):
                        continue

                    own = 0
                    enemy = 0
                    empty = 0

                    for i in range(4):

                        r = row + row_step * i
                        c = col + col_step * i

                        if self.board[r][c] == player:
                            own += 1

                        elif self.board[r][c] == opponent:
                            enemy += 1

                        else:
                            empty += 1

                    if own == 3 and empty == 1:
                        score += 100

                    elif own == 2 and empty == 2:
                        score += 15

                    if enemy == 3 and empty == 1:
                        score -= 120

                    elif enemy == 2 and empty == 2:
                        score -= 18

        if score > 900:
            score = 900

        elif score < -900:
            score = -900

        return score

    def show(self):

        print("\n  " + " ".join(COLUMNS))

        for row in range(ROWS):
            print(f"{row + 1} " + " ".join(self.board[row]))

        player1 = 0
        player2 = 0

        for row in self.board:
            player1 += row.count("1")
            player2 += row.count("2")

        print("\nPlayer 1:", player1, "bidak")
        print("Player 2:", player2, "bidak")


def choose_difficulty():

    print("\nPilih tingkat kesulitan:")
    print("1. Mudah  (Depth 2)")
    print("2. Sedang (Depth 4)")
    print("3. Sulit  (Depth 6)")

    while True:

        choice = input("Pilihan: ").strip()

        if choice in DIFFICULTY:
            return DIFFICULTY[choice]

        print("Pilihan tidak valid.")


def choose_algorithm():

    print("\nPilih algoritma AI:")
    print("1. Negamax")
    print("2. SSS")

    while True:

        choice = input("Pilihan: ").strip()

        if choice == "1":
            return "Negamax"

        elif choice == "2":
            return "SSS"

        print("Pilihan tidak valid.")


def ask_human_move(game):

    moves = game.possible_moves()

    print("\nKolom tersedia:", ", ".join(moves))

    while True:

        move = input(
            "Player " + str(game.current_player) +
            ", pilih kolom (A-G): "
        ).strip().upper()

        if move in moves:
            return move

        print("Kolom tidak tersedia. Silakan coba lagi.")


def show_result(game):

    print("\nGAME SELESAI")

    game.show()

    result = game.winner()

    if result == 0:
        print("\nHasil pertandingan: SERI")

    else:
        print("\nPemenang: Player", result)


def play_game(game, player_names, delay=0):

    move_number = 1

    while not game.is_over():

        player = game.current_player

        print("\nGiliran Player", player, "-", player_names[player - 1])

        game.show()

        player_object = game.players[player - 1]

        if isinstance(player_object, Human_Player):

            move = ask_human_move(game)

        else:

            start_time = time.perf_counter()
            move = player_object.ask_move(game)
            thinking_time = time.perf_counter() - start_time

            print("Waktu berpikir AI:", round(thinking_time, 4), "detik")

        print("Langkah", move_number, ": Player", player, "memilih", move)

        game.make_move(move)
        game.switch_player()

        move_number += 1

        if delay > 0:
            time.sleep(delay)

    show_result(game)


def play_ai_vs_ai():

    name, depth = choose_difficulty()

    print("\nAI vs AI")
    print("Player 1: Negamax")
    print("Player 2: SSS")
    print("Tingkat:", name)
    print("Depth:", depth)

    players = [
        AI_Player(Negamax(depth)),
        AI_Player(SSS(depth))
    ]

    game = ConnectFour(players)

    names = ["Negamax", "SSS"]

    play_game(game, names, 0.5)


def play_human_vs_ai():

    name, depth = choose_difficulty()
    algorithm = choose_algorithm()

    if algorithm == "Negamax":
        ai = AI_Player(Negamax(depth))
    else:
        ai = AI_Player(SSS(depth))

    players = [
        Human_Player(),
        ai
    ]

    game = ConnectFour(players)

    names = ["Human", algorithm]

    print("\nHuman vs AI")
    print("Player 1: Human")
    print("Player 2:", algorithm)
    print("Tingkat:", name)
    print("Depth:", depth)

    play_game(game, names)


def main_menu():

    while True:

        print("\nGAME CONNECT FOUR")
        print("1. AI vs AI")
        print("2. Human vs AI")
        print("3. Keluar")

        choice = input("Pilih menu: ").strip()

        if choice == "1":
            play_ai_vs_ai()

        elif choice == "2":
            play_human_vs_ai()

        elif choice == "3":
            print("Terima kasih sudah bermain! ^^")
            break

        else:
            print("Pilihan tidak tersedia.")

        if choice in ("1", "2"):
            input("\nTekan Enter untuk kembali ke menu...")


if __name__ == "__main__":

    try:
        main_menu()

    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")
