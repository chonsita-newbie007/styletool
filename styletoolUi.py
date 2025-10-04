try:
	from PySide6 import QtCore, QtGui, QtWidgets
	from shiboken6 import wrapInstance
except:
	from PySide2 import QtCore, QtGui, QtWidgets
	from shiboken2 import wrapInstance
import maya.OpenMayaUI as omui

IMAGE_DIR = 'C:/Users/HP/Documents/maya/scripts/objectCreator/image'
class StyleToolDialog(QtWidgets.QDialog):
	def __init__(self, parent=None):
		super().__init__(parent)

		self.setWindowTitle('🗿Style Tool')
		self.resize(300,80)

		self.mainLayout = QtWidgets.QVBoxLayout()
		self.setLayout(self.mainLayout)
		self.setStyleSheet(
			'''
				background-color: #662222;
				color: #F5DAA7;
			'''
		)

		self.imageLabel = QtWidgets.QLabel()
		self.imagePixmap = QtGui.QPixmap(f'{IMAGE_DIR}/mylove.png')
		scaledPixmap = self.imagePixmap.scaled(
			QtCore.QSize(300,300),
			QtCore.Qt.KeepAspectRatio,
			QtCore.Qt.SmoothTransformation
		)
		
		self.imageLabel.setPixmap(scaledPixmap)
		self.imageLabel.setAlignment(QtCore.Qt.AlignCenter)

		self.mainLayout.addWidget(self.imageLabel)

		self.nameLayout = QtWidgets.QHBoxLayout()
		self.mainLayout.addLayout(self.nameLayout)
		self.nameLabel = QtWidgets.QLabel('Name:')
		self.nameLabel.setStyleSheet(
			'''
				QLabel{
					font-family: Papyrus;
					font-weight: bold;
					font-size: 16px;
				}
			'''
		)

		self.nameLineEdit = QtWidgets.QLineEdit()
		self.nameLineEdit.setStyleSheet(
			'''
				QLineEdit{
					background-color: #F5DAA7;
					color: #842A3B;
					border-radius: 8px;
					font-family: Papyrus;
					font-weight: bold;
				}
			'''
		)
		self.nameLayout.addWidget(self.nameLabel)
		self.nameLayout.addWidget(self.nameLineEdit)

		self.buttonLayout = QtWidgets.QHBoxLayout()
		self.mainLayout.addLayout(self.buttonLayout)
		self.selectButton = QtWidgets.QPushButton('Select')
		self.selectButton.setStyleSheet(
			'''
				QPushButton {
					background-color: #A3485A;
					border-radius: 12px;
					font-size: 16px;
					font-family: Papyrus;
					font-weight: bold;
					color: #F5DAA7;
					padding: 4px;
				}
				QPushButton:hover{
					background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #842A3B, stop:1 #A3485A);
					}
				QPushButton:pressed{
					background-color: black;
					}

			'''
		)

		self.cancleButton = QtWidgets.QPushButton('Cancle')
		self.cancleButton.setStyleSheet(
			'''
				QPushButton {
					background-color: #A3485A;
					border-radius: 12px;
					font-size: 16px;
					font-family: Papyrus;
					font-weight: bold;
					color: #F5DAA7;
					padding: 4px;
				}
				QPushButton:hover{
					background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #842A3B, stop:1 #A3485A);
					}
				QPushButton:pressed{
					background-color: black;
					}

			'''
		)
		self.buttonLayout.addWidget(self.selectButton)
		self.buttonLayout.addWidget(self.cancleButton)

		self.mainLayout.addStretch()


def run():
	global ui
	try:
		ui.close()
	except:
		pass
	ptr=wrapInstance(int(omui.MQtUtil.mainWindow()), QtWidgets.QWidget)
	ui=StyleToolDialog(parent=ptr)
	ui.show()