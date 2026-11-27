
class HopeChess:
    def __init__(self):
        self.board = [
            ["r", "n", "b", "q", "k", "b", "n", "r"],
            ["p", "p", "p", "p", "p", "p", "p", "p"],
            [".", ".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", ".", "."],
            ["P", "P", "P", "P", "P", "P", "P", "P"],
            ["R", "N", "B", "Q", "K", "B", "N", "R"]
        ]

        self.white_to_move = True

        self.piece_values = {
            "P": 100, "N": 320, "B": 330,
            "R": 500, "Q": 900, "K": 20000
        }

        self.move_history = []

    def print_board(self):
        symbols = {
            "r": "♜", "n": "♞", "b": "♝",
            "q": "♛", "k": "♚", "p": "♟",
            "R": "♖", "N": "♘", "B": "♗",
            "Q": "♕", "K": "♔", "P": "♙",
            ".": "·"
        }

        print("\n    a  b  c  d  e  f  g  h")

        for row in range(8):
            print(8 - row, end="   ")

            for col in range(8):
                print(symbols[self.board[row][col]], end="  ")

            print()

        print("\n    a  b  c  d  e  f  g  h")

    def evaluate_material(self):
        score = 0

        for row in self.board:
            for piece in row:
                if piece == ".":
                    continue

                value = self.piece_values[piece.upper()]

                if piece.isupper():
                    score += value
                else:
                    score -= value

        return score

    def inside_board(self, row, col):
        return 0 <= row < 8 and 0 <= col < 8

    def is_enemy(self, piece, white):
        if piece == ".":
            return False

        return piece.islower() if white else piece.isupper()

    def get_moves(self, row, col):
        piece = self.board[row][col]

        if piece == ".":
            return []

        white = piece.isupper()
        kind = piece.upper()
        moves = []

        def add_move(r, c):
            if not self.inside_board(r, c):
                return False

            target = self.board[r][c]

            if target == ".":
                moves.append((r, c))
                return True

            if self.is_enemy(target, white):
                moves.append((r, c))

            return False

        if kind == "P":
            direction = -1 if white else 1
            start_row = 6 if white else 1
            next_row = row + direction

            if self.inside_board(next_row, col):
                if self.board[next_row][col] == ".":
                    moves.append((next_row, col))

                    double_row = row + 2 * direction

                    if row == start_row and self.board[double_row][col] == ".":
                        moves.append((double_row, col))

                for dc in [-1, 1]:
                    target_col = col + dc

                    if self.inside_board(next_row, target_col):
                        target = self.board[next_row][target_col]

                        if self.is_enemy(target, white):
                            moves.append((next_row, target_col))

        elif kind == "N":
            jumps = [
                (-2, -1), (-2, 1), (-1, -2), (-1, 2),
                (1, -2), (1, 2), (2, -1), (2, 1)
            ]

            for dr, dc in jumps:
                add_move(row + dr, col + dc)

        elif kind in ["B", "R", "Q"]:
            directions = []

            if kind in ["B", "Q"]:
                directions += [
                    (-1, -1), (-1, 1),
                    (1, -1), (1, 1)
                ]

            if kind in ["R", "Q"]:
                directions += [
                    (-1, 0), (1, 0),
                    (0, -1), (0, 1)
                ]

            for dr, dc in directions:
                r, c = row + dr, col + dc

                while self.inside_board(r, c):
                    if not add_move(r, c):
                        break

                    r += dr
                    c += dc

        elif kind == "K":
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue

                    add_move(row + dr, col + dc)

        return moves

    def make_move(self, start, end):
        start_row, start_col = start
        end_row, end_col = end

        piece = self.board[start_row][start_col]

        if piece == ".":
            print("There is no piece on the starting square.")
            return False

        if end not in self.get_moves(start_row, start_col):
            print("Invalid move.")
            return False

        captured_piece = self.board[end_row][end_col]

        self.move_history.append({
            "start": start,
            "end": end,
            "piece": piece,
            "captured": captured_piece,
            "previous_turn": self.white_to_move
        })

        self.board[end_row][end_col] = piece
        self.board[start_row][start_col] = "."

        self.white_to_move = not self.white_to_move

        return True

    def undo_move(self):
        if not self.move_history:
            print("There is no move to undo.")
            return False

        move = self.move_history.pop()

        start_row, start_col = move["start"]
        end_row, end_col = move["end"]

        self.board[start_row][start_col] = move["piece"]
        self.board[end_row][end_col] = move["captured"]

        self.white_to_move = move["previous_turn"]

        return True

    def start(self):
        print("=" * 35)
        print("       HOPECHESS ENGINE")
        print("          VERSION 0.4")
        print("=" * 35)

        print("\nINITIAL POSITION")
        self.print_board()

        print("\nMaking move: e2 to e4")

        if self.make_move((6, 4), (4, 4)):
            self.print_board()
            print("Material evaluation:", self.evaluate_material())

        print("\nUndoing move...")

        if self.undo_move():
            self.print_board()
            print("Material evaluation:", self.evaluate_material())

        print("\nMove and undo test completed!")


if __name__ == "__main__":
    engine = HopeChess()
    engine.start()

