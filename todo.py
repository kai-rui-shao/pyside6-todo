from PySide6.QtWidgets import QMainWindow,QInputDialog,QMenu,QListWidgetItem,QApplication
from PySide6.QtCore import Qt
from ui_todo import Ui_MainWindow
from qt_material import apply_stylesheet
from PySide6.QtGui import QIcon,QKeySequence,QShortcut,QFont,QColor
import json
import os

class MainWindow(QMainWindow, Ui_MainWindow):
    def load_tasks(self):
        if os.path.exists(self.todo_file):
            with open(self.todo_file,"r",encoding="utf-8") as f:
                self.tasks = json.load(f)
            for t in self.tasks:
                if "priority" not in t:
                    t["priority"]=0
        else:
            self.tasks=[]

    def save_tasks(self):
        with open(self.todo_file,"w",encoding="utf-8") as f:
            json.dump(self.tasks,f,ensure_ascii=False,indent=2)

    def on_btn_add(self):
        text = self.ui.lineEdit.text().strip()
        if not text:
            return
        #读取下拉优先级
        pri = self.ui.cbo_priority.currentIndex()

        new_task = {
            "text": text,
            "done": False,
            "priority": pri
        }
        self.tasks.append(new_task)
        self.save_tasks()
        self.ui.lineEdit.clear()
        self.refresh_list()

    def get_priority_color(self, pri:int):
        from PySide6.QtGui import QColor
        if pri == 2:
            return QColor("#ff4444")
        elif pri == 1:
            return QColor("#4488ff")
        else:
            return QColor("#dddddd")

    def toggle_done(self, item):
        idx = self.listWidget.row(item)
        old_text = self.tasks[idx]["text"]
        # 弹出输入对话框编辑文本
        new_text, ok = QInputDialog.getText(self, "编辑任务", "修改任务内容：", text=old_text)
        if ok and new_text.strip():
            self.tasks[idx]["text"] = new_text.strip()
            self.refresh_list()
            self.save_tasks()
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.ui: Ui_MainWindow=self
        self.setWindowTitle("Todo待办")
        self.setStyleSheet("""
    QMainWindow{
        background-color:#1e1e2f;
    }

    QLineEdit{
        background-color:#2d2d44;
        color:#ffffff;
        border:1px solid #444466;
        border-radius:10px;
        padding:9px 12px;
        font-size:14px;
    }
    QLineEdit:focus{
        border:1px solid #409eff;
    }

    QPushButton{
        background-color:#3b82f6;
        color:#ffffff;
        border:none;
        border-radius:10px;
        padding:9px 16px;
        font-size:14px;
        font-weight:500;
    }
    QPushButton:hover{
        background-color:#2563eb;
    }
    QPushButton:pressed{
        background-color:#1d4ed8;
    }

    QListWidget{
        background-color:#252538;
        border:1px solid #383852;
        border-radius:12px;
        padding:6px;
        font-size:14px;
        color:#f0f0f0;
    }
    QListWidget::item{
        padding:10px 12px;
        border-radius:8px;
        margin:3px 2px;
    }
    QListWidget::item:hover{
        background-color:#343450;
    }
    QListWidget::item:selected{
        background-color:#2c4070;
        color:#ffffff;
    }
    QComboBox{
        background-color:#2d2d44;
        color:#ffffff;
        border:1px solid #444466;
        border-radius:8px;
        padding:6px 10px;
    }
    QComboBox::drop-down{
        border:none;
    }
    QComboBox::drop-arrow{
        image: none;
        border-left:5px solid transparent; 
        border-right:5px solid transparent; 
        border-top:6px solid #ffffff; 
    }
    QComboBox QAbstrcatItemView{
        background-color:#242438;
        color:#ffffff;
        selection-background-color:#2c4078;
    }
    """)
        self.todo_file = "todo.json"
        self.tasks = []
        self.load_tasks()

        # 绑定信号
        self.btnAdd.clicked.connect(self.on_btn_add)
        self.btnDel.clicked.connect(self.delete_task)
        self.listWidget.itemDoubleClicked.connect(self.toggle_done)
        self.btnClearAll.clicked.connect(self.clear_all)# 开启列表右键菜单
        self.listWidget.setContextMenuPolicy(Qt.CustomContextMenu)
        self.listWidget.customContextMenuRequested.connect(self.show_right_menu)
        self.le_search.textChanged.connect(self.filter_tasks)
        # Ctrl + F 定位到搜索框
        shortcut_search = QShortcut(QKeySequence("Ctrl+F"), self)
        def focus_search():
            self.le_search.setFocus()
            self.le_search.selectAll()
        shortcut_search.activated.connect(focus_search)
        shortcut_del=QShortcut(QKeySequence("Delete"),self)
        shortcut_del.activated.connect(self.delete_selected)
        self.combo_filter.addItems(["全部任务","只看已完成","只看未完成"])
        self.combo_filter.currentIndexChanged.connect(self.filter_tasks)
        self.refresh_list()
    def delete_selected(self):
        item=self.listWidget.currentItem()
        if not item:
            return
        row = self.listWidget.currentRow()
        del self.tasks[row]
        self.refresh_list()
        self.save_tasks()
    def delete_task(self):
        row = self.listWidget.currentRow()
        if row == -1:
            return #没选中就什么都不做
        del self.tasks[row]
        self.refresh_list()
        self.save_tasks()
    def clear_all(self):
        self.tasks.clear()
        self.refresh_list()
        self.save_tasks()
    def show_right_menu(self, pos):
        item = self.listWidget.itemAt(pos)
        if not item:
            return
        idx = self.listWidget.row(item)
        menu = QMenu()
        act_toggle = menu.addAction("切换任务状态")
        act_del = menu.addAction("删除此项")

        action = menu.exec(self.listWidget.mapToGlobal(pos))
        if action == act_toggle:
            self.tasks[idx]["done"] = not self.tasks[idx]["done"]
            self.refresh_list()
            self.save_tasks()
        elif action == act_del:
            del self.tasks[idx]
            self.refresh_list()
            self.save_tasks()
    def filter_tasks(self):
        keyword = self.le_search.text().strip().lower()
        if not keyword:
            # 搜索框为空，显示全部任务
            self.refresh_list()
            return
        # 筛选匹配关键词的任务
        filtered = []
        for t in self.tasks:
            if keyword in t["text"].lower():
                filtered.append(t)
        self.refresh_list(filtered)
    def refresh_list(self):
        from PySide6.QtWidgets import QListWidgetItem
        from PySide6.QtGui import QFont

        self.ui.listWidget.clear()
        #高优先级排在最上面
        self.tasks.sort(key=lambda x:x["priority"], reverse=True)

        for t in self.tasks:
            item = QListWidgetItem()
            item.setText(t["text"])
            item.setForeground(self.get_priority_color(t["priority"]))

            if t["done"]:
                f = QFont()
                f.setStrikeOut(True)
                item.setFont(f)

            item.setData(100, t)
            self.ui.listWidget.addItem(item)

if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon("todo_icon.ico"))
    #apply_stylesheet(app,theme='dark_blue.xml')
    w = MainWindow()
    w.show()
    app.exec()