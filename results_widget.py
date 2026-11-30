from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel, QVBoxLayout, QPushButton
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import Qt, pyqtSignal, QSize
from tips_dialog import TipsDialog


class ResultsWidget(QWidget):
    new_try_requested_signal = pyqtSignal()
    change_student_requested_signal = pyqtSignal()
    
    currentLevel = 0
    pendingText = 'Dein Durchlauf wird noch ausgewertet. Einen Moment bitte …'
    levelTexts = [
        'Die Aufzeichnung wurde innerhalb weniger Sekunden abgebrochen und daher nicht ausgewertet.',
        'Du verfügst über Grundkenntnisse und Grundfertigkeiten. Übe weiter, um noch mehr Sicherheit zu bekommen.',
        'Du kennst die wichtigen Aspekte der Einzelknopfnaht und kannst diese fortgeschritten anwenden.',
        'Du bist mit allen Aspekten der Einzelknopfnaht vertraut und kannst diese geschickt anwenden.'
    ]
    
    # None = eval still running
    def __init__(self, result_level_to_display: int):
        super().__init__()

        self.starLabel = QLabel()
        self.starLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.textLabel = QLabel()
        self.textLabel.setTextFormat(Qt.TextFormat.RichText)
        self.textLabel.setWordWrap(True)

        font = self.textLabel.font()
        font.setPointSize(28)
        self.textLabel.setFont(font)

        self.helpButton = QPushButton('Tips')
        self.helpButton.clicked.connect(self.help_button_clicked)
        self.helpButton.setFont(font)

        self.newTryButton = QPushButton('Neuer Durchlauf')
        self.newTryButton.clicked.connect(self.start_new_try)
        self.newTryButton.setFont(font)

        self.newStudentButton = QPushButton('Andere Person')
        self.newStudentButton.clicked.connect(self.change_student)
        self.newStudentButton.setFont(font)
        
        buttonLayout = QHBoxLayout()
        buttonLayout.addStretch()
        buttonLayout.addWidget(self.helpButton)
        buttonLayout.addSpacing(15)
        buttonLayout.addWidget(self.newTryButton)
        buttonLayout.addSpacing(15)
        buttonLayout.addWidget(self.newStudentButton)
        buttonLayout.addStretch()
        
        contentLayout = QVBoxLayout()
        contentLayout.addStretch()
        contentLayout.addWidget(self.starLabel)
        contentLayout.addSpacing(20)
        contentLayout.addWidget(self.textLabel)
        contentLayout.addSpacing(25)
        contentLayout.addLayout(buttonLayout)
        contentLayout.addStretch()

        mainLayout = QHBoxLayout()
        mainLayout.addStretch()
        mainLayout.addLayout(contentLayout)
        mainLayout.addStretch()

        self.setLayout(mainLayout)
        
        if result_level_to_display is None:
            self.set_pending()
        else:
            self.set_result(result_level_to_display)
    
    def set_pending(self):
        self.starLabel.hide()
        self.textLabel.setText(self.pendingText)
        # Disabled so a new recording can't start while the old evaluation
        # is still using the shared frame lists.
        self.helpButton.setEnabled(False)
        self.newTryButton.setEnabled(False)
        self.newStudentButton.setEnabled(False)
    
    def set_result(self, level: int):
        self.currentLevel = level
        
        # We use icon here, since SVG -> Icon -> Pixmap has higher base resolution than SVG -> Pixmap pipeline
        starsQIcon = QIcon(f"./graphics/progress_feedback_{level}.svg")
        starsPixmap = starsQIcon.pixmap(QSize(485, 155), QIcon.Mode.Normal, QIcon.State.On)
        self.starLabel.setPixmap(starsPixmap.scaledToHeight(120, Qt.TransformationMode.SmoothTransformation))
        self.starLabel.show()
        
        self.textLabel.setText(self.levelTexts[level])
        self.helpButton.setEnabled(True)
        self.newTryButton.setEnabled(True)
        self.newStudentButton.setEnabled(True)
    
    def start_new_try(self):
        self.new_try_requested_signal.emit()
    
    def change_student(self):
        self.change_student_requested_signal.emit()
    
    def help_button_clicked(self):
        dialog = TipsDialog(self.currentLevel)
        dialog.exec()