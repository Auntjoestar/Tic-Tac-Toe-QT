from PyQt6.QtCore import QSize
from PyQt6.QtWidgets import  QPushButton, QWidget

class Square(QPushButton):
    """
    Represents a single square on the Tic-Tac-Toe board. 
    Inherits from QPushButton to leverage its click and visual capabilities.
    """
    def __init__(self, row: int, col: int, parent=None) -> None:
        # Initialize the base class (QPushButton)
        super().__init__("", parent) 
        
        # Store position data and current value (for external reference)
        self.row = row
        self.col = col
        self.value = "" # Stores 'X', 'O', or ''
        
        # Styling and sizing
        self.setFixedSize(QSize(100, 100))
        self.setStyleSheet("""
            font-size: 40pt; 
            font-weight: bold; 
            color: #333; 
            background-color: #AE75DA;
            border: 2px solid #555;
            border-radius: 8px;
        """)