import sqlite3
import os
import sys
class ionic_bond:
    def __init__(self):
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        if getattr(sys, 'frozen', False):
            BASE_DIR = sys._MEIPASS
        db_path = os.path.join(BASE_DIR, "..", "data", "elements.db")
        self.con = sqlite3.connect(db_path)
        self.cur = self.con.cursor()
        self.cur = self.con.cursor()
    def select_metals_eleman(self):
        self.cur.execute("select * from metals ")
        return self.cur.fetchall()
        return self.cur.fetchall()
    def select_not_metals(self):
        self.cur.execute("select * from nonmetals ")
        return self.cur.fetchall()
    def select_ions(self):
        self.cur.execute("select * from polyatomic_ions ")
        return self.cur.fetchall()