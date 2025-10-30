from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import (
    QApplication,
    QGridLayout,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
import sys

from components.Square import Square


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Tic Tac Toe")
        self.setFixedSize(QSize(360, 420))
        self.setStyleSheet("background-color: #9112BC")

        # State
        self.current_player = "X"
        self.board_state = [["" for _ in range(3)] for _ in range(3)]
        self.moves_made = 0
        self.game_over = False

        # UI declaration
        central_widget = QWidget()
        main_layout = QVBoxLayout(central_widget)
        self.setCentralWidget(central_widget)

        # Board Layout
        self.grid_layout = QGridLayout()
        self.grid_layout.setSpacing(5)

        # Status
        self.status_label = QPushButton(f"Player {self.current_player}'s Turn")
        self.status_label.setFixedSize(QSize(350, 40))
        self.status_label.setStyleSheet(
            "font-size: 14pt; background-color:#000000; color: #CC66DA; border-radius: 5px;"
        )

        # Reset Game
        reset_button = QPushButton("New Game")
        reset_button.setFixedSize(350, 40)
        reset_button.setStyleSheet(
            "font-size: 14pt; background-color: #FAEB92; color: #000000; border-radius: 5px;"
        )
        reset_button.clicked.connect(self.reset_game)

        main_layout.addWidget(self.status_label, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addLayout(self.grid_layout)
        main_layout.addWidget(reset_button, alignment=Qt.AlignmentFlag.AlignCenter)

        self._initialize_board()

    def _initialize_board(self):
        for row in range(3):
            for col in range(3):
                square = Square(row, col, self)

                square.clicked.connect(self.handle_square_click)

                self.grid_layout.addWidget(square, row, col)

    def handle_square_click(self):
        if self.game_over:
            return

        square = self.sender()

        if not isinstance(square, Square):
            self._end_game("Error: Sender is not of type Square")
            return

        if self.board_state[square.row][square.col] != "":
            return

        self.moves_made += 1

        if square.value == "":
            square.setText(self.current_player)
            square.value = self.current_player
            self.board_state[square.row][square.col] = self.current_player
            square.setEnabled(True)

        if self._check_for_win(square.row, square.col):
            self._end_game(f"Player {self.current_player} Wins!", self.current_player)
            return
        if self.moves_made == 9:
            self._end_game("It's a draw!")
            return

        self.current_player = "0" if self.current_player == "X" else "X"
        self.status_label.setText(f"Player {self.current_player}'s Turn")

    def _check_for_win(self, row, col):
        player = self.current_player
        board = self.board_state

        if all(board[row][i] == player for i in range(3)):
            return True
        if all(board[i][col] == player for i in range(3)):
            return True
        # check diagonal
        if row == col and all(board[i][i] == player for i in range(3)):
            return True
        # check antidiagonal
        if row + col == 2 and all(board[i][2 - i] == player for i in range(3)):
            return True

    def _end_game(self, message: str, winner: str | None = None):
        background_color = "2C2C2C"
        if winner:
            background_color = "CF0F47" if winner == "X" else "450693"
        self.game_over = True
        self.status_label.setText(message)
        self.status_label.setStyleSheet(
            f"font-size: 14pt; background-color: #{background_color}; color: white; border-radius: 5px;"
        )

        for i in range(self.grid_layout.count()):
            widget = self.grid_layout.itemAt(i).widget()
            if isinstance(widget, Square):
                widget.setEnabled(False)

    def reset_game(self):
        """Resets the game state and UI."""
        self.current_player = "X"
        self.board_state = [["" for _ in range(3)] for _ in range(3)]
        self.moves_made = 0
        self.game_over = False

        self.status_label.setText(f"Player {self.current_player}'s Turn")
        self.status_label.setStyleSheet(
            "font-size: 14pt; background-color: #000000; color: #CC66DA; border-radius: 5px;"
        )

        # Reset all Square widgets
        for i in range(self.grid_layout.count()):
            widget = self.grid_layout.itemAt(i).widget()
            if isinstance(widget, Square):
                widget.setText("")
                widget.value = ""
                widget.setEnabled(True)
                widget.setStyleSheet(
                    widget.styleSheet().replace("color: red;", "color: #333;")
                )  # Reset any temporary color changes


app = QApplication(sys.argv)


app.setStyle("fusion")

window = MainWindow()
window.show()

app.exec()

