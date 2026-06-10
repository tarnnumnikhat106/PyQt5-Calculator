import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QVBoxLayout, QGridLayout
from PyQt5.QtCore import Qt

class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        
    def initUI(self):
        # Window settings
        self.setWindowTitle('PyQt5 Calculator')
        self.setFixedSize(300, 400)
        
        # Layouts
        main_layout = QVBoxLayout()
        grid_layout = QGridLayout()
        
        # Display Screen
        self.display = QLineEdit()
        self.display.setFixedHeight(50)
        self.display.setReadOnly(True)
        # Fix for Alignment Error: Using proper Qt Flag
        self.display.setAlignment(Qt.AlignRight) 
        self.display.setStyleSheet("font-size: 20px; padding: 5px;")
        main_layout.addWidget(self.display)
        
        # Buttons layout
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            'C', '0', '=', '+'
        ]
        
        row = 0
        col = 0
        for button_text in buttons:
            button = QPushButton(button_text)
            button.setFixedSize(60, 60)
            button.setStyleSheet("font-size: 18px;")
            button.clicked.connect(self.on_click)
            grid_layout.addWidget(button, row, col)
            
            col += 1
            if col > 3:
                col = 0
                row += 1
                
        main_layout.addLayout(grid_layout)
        self.setLayout(main_layout)
        
    def on_click(self):
        sender = self.sender()
        text = sender.text()
        
        if text == 'C':
            self.display.clear()
        elif text == '=':
            try:
                # Evaluate the expression safely
                result = str(eval(self.display.text()))
                self.display.setText(result)
            except ZeroDivisionError:
                self.display.setText("Error (Div by 0)")
            except Exception:
                self.display.setText("Error")
        else:
            current_text = self.display.text()
            self.display.setText(current_text + text)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    calc = Calculator()
    calc.show()
    sys.exit(app.exec_())