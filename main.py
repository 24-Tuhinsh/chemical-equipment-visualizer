import sys
import requests
from PyQt5.QtWidgets import QApplication, QPushButton, QFileDialog, QWidget, QVBoxLayout

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Chemical Equipment Visualizer")

        layout = QVBoxLayout()
        btn = QPushButton("Upload CSV")
        btn.clicked.connect(self.upload_csv)
        layout.addWidget(btn)

        self.setLayout(layout)

    def upload_csv(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select CSV")
        if path:
            files = {'file': open(path, 'rb')}
            requests.post("http://127.0.0.1:8000/api/upload/", files=files)

app = QApplication(sys.argv)
window = App()
window.show()
sys.exit(app.exec_())

# http://127.0.0.1:8000/
# http://127.0.0.1:8000/api/upload/