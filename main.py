from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QFileDialog
from PIL import Image
import json
import os
import shutil

class Ui_MainWindow(object):
    def __init__(self):
        self.current_image_path = None

    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(403, 325)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.label_note = QtWidgets.QLabel(self.centralwidget)
        self.label_note.setGeometry(QtCore.QRect(10, 10, 101, 16))
        self.label_note.setObjectName("label_note")
        self.input_text = QtWidgets.QPlainTextEdit(self.centralwidget)
        self.input_text.setGeometry(QtCore.QRect(10, 30, 381, 71))
        self.input_text.setObjectName("input_text")
        self.gridLayoutWidget = QtWidgets.QWidget(self.centralwidget)
        self.gridLayoutWidget.setGeometry(QtCore.QRect(10, 110, 381, 54))
        self.gridLayoutWidget.setObjectName("gridLayoutWidget")
        self.action_buttons = QtWidgets.QGridLayout(self.gridLayoutWidget)
        self.action_buttons.setContentsMargins(0, 0, 0, 0)
        self.action_buttons.setObjectName("action_buttons")
        self.btn_save = QtWidgets.QPushButton(self.gridLayoutWidget)
        self.btn_save.setObjectName("btn_save")
        self.action_buttons.addWidget(self.btn_save, 0, 2, 1, 1)
        self.btn_black_white = QtWidgets.QPushButton(self.gridLayoutWidget)
        self.btn_black_white.setObjectName("btn_black_white")
        self.action_buttons.addWidget(self.btn_black_white, 0, 1, 1, 1)
        self.btn_add_photo = QtWidgets.QPushButton(self.gridLayoutWidget)
        self.btn_add_photo.setObjectName("btn_add_photo")
        self.action_buttons.addWidget(self.btn_add_photo, 0, 0, 1, 1)
        self.photo = QtWidgets.QLabel(self.centralwidget)
        self.photo.setGeometry(QtCore.QRect(10, 170, 381, 141))
        self.photo.setText("")
        self.photo.setPixmap(QtGui.QPixmap("../../Users/Айгиза/OneDrive/Изображения/image_1.jpg"))
        self.photo.setScaledContents(True)
        self.photo.setObjectName("photo")
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        self.btn_add_photo.clicked.connect(self.open_image)
        self.btn_black_white.clicked.connect(self.blackAndWhite)
        self.btn_save.clicked.connect(self.save_note)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Notes"))
        self.label_note.setText(_translate("MainWindow", "Введите заметку:"))
        self.btn_save.setText(_translate("MainWindow", "Сохранить"))
        self.btn_black_white.setText(_translate("MainWindow", "Ч/Б"))
        self.btn_add_photo.setText(_translate("MainWindow", "Добавить фото"))

    def open_image(self):
        self.current_image_path = None
        file_name = QFileDialog.getOpenFileName(None, "Выберите фото", "C:/", "Images (*.png *.jpg *.jpeg)")[0]
        if file_name:
            self.current_image_path = file_name
            pixmap = QtGui.QPixmap(file_name)
            self.photo.setPixmap(pixmap)

    def blackAndWhite(self):
        if not self.current_image_path:
            return
        img = Image.open(self.current_image_path)
        bw_img = img.convert("L")
        bw_img.save("fiter_bw.png")
        self.photo.setPixmap(QtGui.QPixmap("fiter_bw.png"))
        self.current_image_path = "fiter_bw.png"

    def save_note(self):
        os.makedirs("note_images", exist_ok=True)
        img_path = None
        if self.current_image_path:
            img_path = f"note_images/{os.path.basename(self.current_image_path)}"
            shutil.copy(self.current_image_path, img_path)
        try:
            notes = json.load(open("notes.json", "r", encoding="utf-8"))
        except:
            notes = []
        notes.append({"text": self.input_text.toPlainText(), "image": img_path})
        json.dump(notes, open("notes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=4)

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
