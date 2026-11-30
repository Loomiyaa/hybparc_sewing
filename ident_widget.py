from blake3 import blake3
from PyQt6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QLabel, QLineEdit, QPushButton
from PyQt6.QtGui import QFont, QRegularExpressionValidator
from PyQt6.QtCore import Qt, pyqtSignal, QRegularExpression, QTimer


class IdentWidget(QWidget):
    matrikel_submitted_signal = pyqtSignal(str)

    MATRIKEL_LENGTH = 7
    HASH_BYTES = 6          # Length of hash result in bytes (hex string is twice as long)
    ANON_IDENT = 'unknownDiva'

    def __init__(self):
        super().__init__()

        mediumFont = QFont()
        mediumFont.setPointSize(28)

        smallFont = QFont()
        smallFont.setPointSize(18)

        textLabel = QLabel('Bitte gib deine Matrikelnummer ein:')
        textLabel.setTextFormat(Qt.TextFormat.RichText)
        textLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        textLabel.setFont(mediumFont)

        hintLabel = QLabel('Deine Matrikelnummer wird kryptographisch anonymisiert. Das Ergebnis hilft uns, die Software weiterzuentwickeln.')
        hintLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        hintLabel.setFont(smallFont)

        self.matLineEdit = QLineEdit()
        self.matLineEdit.setMinimumWidth(300)
        self.matLineEdit.setMaximumWidth(450)
        self.matLineEdit.setFont(mediumFont)
        self.matLineEdit.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.matLineEdit.setMaxLength(self.MATRIKEL_LENGTH)
        self.matLineEdit.setValidator(
            QRegularExpressionValidator(QRegularExpression(rf'\d{{0,{self.MATRIKEL_LENGTH}}}'))
        )
        self.matLineEdit.textChanged.connect(self.handle_text_changed)
        self.matLineEdit.returnPressed.connect(self.handle_continue_pressed)

        self.continueButton = QPushButton('Weiter')
        self.continueButton.setFont(mediumFont)
        self.continueButton.setMaximumWidth(150)
        self.continueButton.setEnabled(False)
        self.continueButton.clicked.connect(self.handle_continue_pressed)

        self.anonButton = QPushButton('Ohne fortfahren')
        self.anonButton.setFont(mediumFont)
        self.anonButton.clicked.connect(self.handle_anon_pressed)

        buttonLayout = QHBoxLayout()
        buttonLayout.addStretch()
        buttonLayout.addWidget(self.anonButton)
        buttonLayout.addSpacing(15)
        buttonLayout.addWidget(self.continueButton)
        buttonLayout.addStretch()

        verticalLayout = QVBoxLayout()
        verticalLayout.addStretch()
        verticalLayout.addWidget(textLabel)
        verticalLayout.addSpacing(20)
        verticalLayout.addWidget(self.matLineEdit)
        verticalLayout.setAlignment(self.matLineEdit, Qt.AlignmentFlag.AlignHCenter)
        verticalLayout.addSpacing(15)
        verticalLayout.addWidget(hintLabel)
        verticalLayout.addSpacing(10)
        verticalLayout.addLayout(buttonLayout)
        verticalLayout.addStretch()

        mainLayout = QHBoxLayout()
        mainLayout.addStretch()
        mainLayout.addLayout(verticalLayout)
        mainLayout.addStretch()

        self.setLayout(mainLayout)
        QTimer.singleShot(0, self.matLineEdit.setFocus)

    def hash_matrikel(self, matrikel: str) -> str:
        return blake3(matrikel.encode()).hexdigest(self.HASH_BYTES)

    def is_input_valid(self) -> bool:
        return len(self.matLineEdit.text().strip()) == self.MATRIKEL_LENGTH

    def handle_text_changed(self):
        self.continueButton.setEnabled(self.is_input_valid())

    def handle_continue_pressed(self):
        if not self.is_input_valid():
            return

        ident = self.hash_matrikel(self.matLineEdit.text())
        self.matrikel_submitted_signal.emit(ident)

    def handle_anon_pressed(self):
        self.matrikel_submitted_signal.emit(self.ANON_IDENT)