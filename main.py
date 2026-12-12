
from logic import *

def main():
    #genuinely copy pasted from the TV version because it is the exact same
   application = QApplication([])
   window = Logic()
   window.show()
   application.exec()

if __name__ == '__main__':
    main()