import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)
       
        label = QLabel("Hello", self)
        label.setFont(QFont("Arial", 30))
        label.setGeometry(0, 0, 500, 100)
        label.setStyleSheet("color: #c519e3;"
                            "background-color: #18db62;"
                            "font-weight: bold;"
                            "font-stle: italic;"
                            "text-decoration: underline;")
        # label.setAlignment(Qt.AlignTop) # VERTICALLY TOP
        # label.setAlignment(Qt.AlignBottom)# VERTICALLY BOTTOM
        # label.setAlignment(Qt.AlignVCenter)# VERTICALLY CENTER

        # label.setAlignment(Qt.AlignHRight)# HORIZONTALLY RIGHT
        # label.setAlignment(Qt.AlignHCenter)# HORIZONTALLY CENTER
        # label.setAlignment(Qt.AlignLeft)# HORIZONTALLY LEFT

        # label.setAlignment(Qt.AlignHCenter | Qt.AlignTop)# CENTER & TOP
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom)# CENTER & BOTTOM
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter)# CENTER & BOTTOM
        label.setAlignment(Qt.AlignCenter) # CENTER & CENTER



def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()