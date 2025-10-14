import sys
import re
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QHBoxLayout,
    QVBoxLayout, QTextEdit, QTableWidget, QTableWidgetItem,
    QHeaderView, QLabel, QTabWidget, QPushButton
)
from PyQt6.QtCore import Qt
from backend.lexer import tokenize

class SeaStackIDE(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("SeaStack Compiler")
        self.setGeometry(100, 100, 1200, 800)

        # Create the central widget and main horizontal layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QHBoxLayout(self.central_widget)

        # Left Panel (Text Editor & Logs)
        self.left_panel_layout = QVBoxLayout()
        self.main_layout.addLayout(self.left_panel_layout, 2)

        # Code Editor
        self.text_editor = QTextEdit()
        self.text_editor.setPlaceholderText("Enter your code here...")
        self.left_panel_layout.addWidget(self.text_editor, 3)

        # Logs/Errors Tab Widget
        self.log_tab_widget = QTabWidget()
        
        # Compiler Logs Panel
        self.compiler_logs_text = QTextEdit()
        self.compiler_logs_text.setReadOnly(True)
        self.compiler_logs_text.setPlaceholderText("Compiler logs...")
        self.log_tab_widget.addTab(self.compiler_logs_text, "Compiler Logs")

        # Compiler Errors Panel
        self.compiler_errors_text = QTextEdit()
        self.compiler_errors_text.setReadOnly(True)
        self.compiler_errors_text.setPlaceholderText("Compiler Errors...")
        self.log_tab_widget.addTab(self.compiler_errors_text, "Compiler Errors")
        
        self.left_panel_layout.addWidget(self.log_tab_widget, 1)

        # Right Panel (Lexer Output) 
        self.right_panel_layout = QVBoxLayout()
        self.main_layout.addLayout(self.right_panel_layout, 1)

        # Lexer/Parser Output Table
        self.output_table = QTableWidget()
        self.output_table.setColumnCount(2)
        self.output_table.setHorizontalHeaderLabels(["Lexeme", "Token"])
        self.output_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        
        self.right_panel_layout.addWidget(self.output_table, 1)

        # Run Lexer Button
        self.run_button = QPushButton("Run")
        self.right_panel_layout.addWidget(self.run_button)
        self.run_button.clicked.connect(self.run_lexer)

    def run_lexer(self):
        source_code = self.text_editor.toPlainText()
        self.output_table.setRowCount(0)
        self.compiler_logs_text.clear()
        self.compiler_errors_text.clear()

        # Call the external tokenize function
        tokens, errors = tokenize(source_code)
        
        # Display the results
        self.display_tokens(tokens)
        
        if errors:
            for error in errors:
                self.compiler_errors_text.append(error)
            self.log_tab_widget.setCurrentIndex(1)
        else:
            self.compiler_logs_text.append("Lexical analysis complete. No errors found.")
            
    def display_tokens(self, tokens):
        self.output_table.setRowCount(len(tokens))
        for row, (lexeme, token_type) in enumerate(tokens):
            self.output_table.setItem(row, 0, QTableWidgetItem(lexeme))
            self.output_table.setItem(row, 1, QTableWidgetItem(token_type))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    
    # CSS wannabee
    # app.setStyleSheet("""
    #     QMainWindow, QWidget, QTextEdit, QTableWidget, QTabWidget {
    #         background-color: #e0e0e0;
    #         color: #333333;
    #         border: 1px solid #a0a0a0;
    #         border-radius: 4px;
    #     }
    #     QTabBar::tab {
    #         background-color: #e0e0e0;
    #         color: #333333;
    #         padding: 8px 15px;
    #         border: 1px solid #a0a0a0;
    #         border-bottom: none;
    #         border-top-left-radius: 4px;
    #         border-top-right-radius: 4px;
    #         margin-right: 2px;
    #     }
    #     QTabBar::tab:selected {
    #         background-color: #c0c0c0;
    #         border-color: #a0a0a0;
    #         border-bottom-color: #e0e0e0;
    #     }
    #     QTextEdit, QTableWidget {
    #         background-color: #f8f8f8;
    #         border: 1px solid #cccccc;
    #         padding: 5px;
    #     }
    #     QHeaderView::section {
    #         background-color: #d0d0d0;
    #         color: #333333;
    #         padding: 6px;
    #         border: 1px solid #a0a0a0;
    #         border-radius: 0px;
    #     }
    #     QPushButton {
    #         background-color: #d0d0d0;
    #         padding: 8px;
    #         border-radius: 4px;
    #     }
    #     QPushButton:hover {
    #         background-color: #c0c0c0;
    #     }
    #     QTabWidget::pane {
    #         background: #e0e0e0;
    #         margin-top: -1px;
    #         border-radius: 4px;
    #         padding: 1px;
    #     }
    # """)
    
    window = SeaStackIDE()
    window.show()
    sys.exit(app.exec())