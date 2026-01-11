import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QGridLayout, QLineEdit, QPushButton, QTabWidget, QFormLayout, QLabel

class FinancialCalculator(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Financial Calculator")

        # Dark Theme
        self.setStyleSheet("""
            QWidget {
                background-color: #2b2b2b;
                color: white;
            }
            QLineEdit {
                background-color: #3b3b3b;
                border: 1px solid #555;
                padding: 5px;
            }
            QPushButton {
                background-color: #555;
                border: 1px solid #777;
                padding: 5px;
            }
            QPushButton:hover {
                background-color: #777;
            }
            QTabWidget::pane {
                border: 1px solid #555;
            }
            QTabBar::tab {
                background: #2b2b2b;
                border: 1px solid #555;
                padding: 10px;
            }
            QTabBar::tab:selected {
                background: #3b3b3b;
            }
        """)

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.layout = QVBoxLayout(self.central_widget)
        self.create_widgets()

    def create_widgets(self):
        self.tabs = QTabWidget()
        self.layout.addWidget(self.tabs)

        # Standard Calculator Tab
        self.standard_tab = QWidget()
        self.tabs.addTab(self.standard_tab, "Standard")
        self.standard_layout = QVBoxLayout(self.standard_tab)
        
        # Display
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        font = self.display.font()
        font.setPointSize(24)
        self.display.setFont(font)
        self.standard_layout.addWidget(self.display)

        # Buttons
        self.grid_layout = QGridLayout()
        self.standard_layout.addLayout(self.grid_layout)

        buttons = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("/", 0, 3),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("*", 1, 3),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("-", 2, 3),
            ("0", 3, 0), (".", 3, 1), ("=", 3, 2), ("+", 3, 3),
            ("C", 4, 0, 1, 4)
        ]

        for text, row, col, *span in buttons:
            button = QPushButton(text)
            if span:
                self.grid_layout.addWidget(button, row, col, span[0], span[1])
            else:
                self.grid_layout.addWidget(button, row, col)
            
            if text == "=":
                button.clicked.connect(self.on_equal)
            elif text == "C":
                button.clicked.connect(self.on_clear)
            else:
                button.clicked.connect(self.on_button_click)
        
        # Financial Calculator Tab
        self.financial_tab = QWidget()
        self.tabs.addTab(self.financial_tab, "Financial")
        self.financial_layout = QFormLayout(self.financial_tab)

        self.present_value = QLineEdit()
        self.interest_rate = QLineEdit()
        self.periods = QLineEdit()
        self.future_value_result = QLabel()

        self.financial_layout.addRow("Present Value:", self.present_value)
        self.financial_layout.addRow("Interest Rate (APR %):", self.interest_rate)
        self.financial_layout.addRow("Number of Periods:", self.periods)
        self.financial_layout.addRow("Future Value:", self.future_value_result)

        self.calculate_fv_button = QPushButton("Calculate Future Value")
        self.calculate_fv_button.clicked.connect(self.calculate_future_value)
        self.financial_layout.addWidget(self.calculate_fv_button)

        # Present Value Calculator
        self.future_value_pv = QLineEdit()
        self.interest_rate_pv = QLineEdit()
        self.periods_pv = QLineEdit()
        self.present_value_result = QLabel()

        self.financial_layout.addRow("Future Value:", self.future_value_pv)
        self.financial_layout.addRow("Interest Rate (APR %):", self.interest_rate_pv)
        self.financial_layout.addRow("Number of Periods:", self.periods_pv)
        self.financial_layout.addRow("Present Value:", self.present_value_result)

        self.calculate_pv_button = QPushButton("Calculate Present Value")
        self.calculate_pv_button.clicked.connect(self.calculate_present_value)
        self.financial_layout.addWidget(self.calculate_pv_button)

        # Number of Periods Calculator
        self.present_value_nper = QLineEdit()
        self.future_value_nper = QLineEdit()
        self.interest_rate_nper = QLineEdit()
        self.nper_result = QLabel()

        self.financial_layout.addRow("Present Value:", self.present_value_nper)
        self.financial_layout.addRow("Future Value:", self.future_value_nper)
        self.financial_layout.addRow("Interest Rate (APR %):", self.interest_rate_nper)
        self.financial_layout.addRow("Number of Periods:", self.nper_result)

        self.calculate_nper_button = QPushButton("Calculate N Periods")
        self.calculate_nper_button.clicked.connect(self.calculate_nper)
        self.financial_layout.addWidget(self.calculate_nper_button)

    def calculate_nper(self):
        try:
            pv = float(self.present_value_nper.text())
            fv = float(self.future_value_nper.text())
            rate = float(self.interest_rate_nper.text()) / 100

            if pv <= 0 or fv <= 0 or rate <= 0:
                self.nper_result.setText("Invalid input")
                return

            from math import log
            nper = log(fv / pv) / log(1 + rate)
            self.nper_result.setText(f"{nper:.2f}")
        except ValueError:
            self.nper_result.setText("Invalid input")



    def calculate_present_value(self):
        try:
            fv = float(self.future_value_pv.text())
            rate = float(self.interest_rate_pv.text()) / 100
            nper = int(self.periods_pv.text())

            pv = fv / ((1 + rate) ** nper)
            self.present_value_result.setText(f"{pv:.2f}")
        except ValueError:
            self.present_value_result.setText("Invalid input")



    def calculate_future_value(self):
        try:
            pv = float(self.present_value.text())
            rate = float(self.interest_rate.text()) / 100
            nper = int(self.periods.text())

            fv = pv * ((1 + rate) ** nper)
            self.future_value_result.setText(f"{fv:.2f}")
        except ValueError:
            self.future_value_result.setText("Invalid input")


    
    def on_button_click(self):
        button = self.sender()
        self.display.setText(self.display.text() + button.text())

    def on_equal(self):
        try:
            result = eval(self.display.text())
            self.display.setText(str(result))
        except Exception:
            self.display.setText("Error")

    def on_clear(self):
        self.display.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FinancialCalculator()
    window.show()
    sys.exit(app.exec())
