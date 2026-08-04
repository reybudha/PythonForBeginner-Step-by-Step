import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMainWindow, QPushButton, QWidget, QHBoxLayout


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.button1 = QPushButton('#1')
        self.button2 = QPushButton('#2')
        self.button3 = QPushButton('#3')
        self.initUI()

    def initUI(self):
        central_Widget = QWidget()
        self.setCentralWidget(central_Widget)

        hbox = QHBoxLayout()

        hbox.addWidget(self.button1)
        hbox.addWidget(self.button2)
        hbox.addWidget(self.button3)

        central_Widget.setLayout(hbox)

        self.button1.setObjectName("button1")
        self.button2.setObjectName("button2")
        self.button3.setObjectName("button3")

        self.setStyleSheet("""
            QPushButton{
                font-size: 40px;
                font-family: Arial;
                padding: 15px 75px;
                margin: 25px;
                border: 3px solid;
                border-radius: 15px;
            }
            QPushButton#button1{
                background-color: #ff3838;
            }
            QPushButton#button2{
                background-color: #56ff52;
            }
            QPushButton#button3{
                background-color: #ff1edd;
            }
            QPushButton#button1:hover{
                background-color: #eaff4e;
            }
            QPushButton#button2:hover{
                background-color: #eaff4e;
            }
            QPushButton#button3:hover{
                background-color: #2dffc9;
            }
        """)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

