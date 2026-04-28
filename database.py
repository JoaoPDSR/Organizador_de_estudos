import sqlite3
from datetime import datetime

class Database:
    def __init__(self):
        self.conn = sqlite3.connect('estudos.db', check_same_thread=False)
        self.criar_tabelas()
    
    def criar_tabelas(self):
        cursor = self.conn.cursor()
        
        # Tabela de cursos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cursos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                instituicao TEXT,
                duracao TEXT,
                data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabela de matérias
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS materias (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                curso_id INTEGER,
                carga_horaria TEXT,
                status TEXT DEFAULT 'em_andamento',
                data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (curso_id) REFERENCES cursos (id)
            )
        ''')
        
        # Tabela de período
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS periodo (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                periodo_atual TEXT,
                ano_letivo TEXT,
                data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Inserir período padrão se não existir
        cursor.execute("SELECT COUNT(*) FROM periodo")
        if cursor.fetchone()[0] == 0:
            cursor.execute("INSERT INTO periodo (periodo_atual, ano_letivo) VALUES (?, ?)", 
                         ("1º Período", str(datetime.now().year)))
        
        self.conn.commit()
    
    def get_cursos(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM cursos ORDER BY data_criacao DESC")
        return cursor.fetchall()
    
    def adicionar_curso(self, nome, instituicao, duracao):
        try:
            cursor = self.conn.cursor()
            cursor.execute("INSERT INTO cursos (nome, instituicao, duracao) VALUES (?, ?, ?)",
                         (nome, instituicao, duracao))
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Erro ao adicionar curso: {e}")
            return False
    
    def get_materias(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT m.id, m.nome, c.nome as curso_nome, m.carga_horaria, m.status 
            FROM materias m
            LEFT JOIN cursos c ON m.curso_id = c.id
            ORDER BY m.data_criacao DESC
        ''')
        return cursor.fetchall()
    
    def adicionar_materia(self, nome, curso_id, carga_horaria, status):
        try:
            cursor = self.conn.cursor()
            cursor.execute("INSERT INTO materias (nome, curso_id, carga_horaria, status) VALUES (?, ?, ?, ?)",
                         (nome, curso_id, carga_horaria, status))
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Erro ao adicionar matéria: {e}")
            return False
    
    def get_periodo(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT periodo_atual, ano_letivo FROM periodo ORDER BY id DESC LIMIT 1")
        return cursor.fetchone()
    
    def atualizar_periodo(self, periodo, ano):
        try:
            cursor = self.conn.cursor()
            cursor.execute("INSERT INTO periodo (periodo_atual, ano_letivo) VALUES (?, ?)",
                         (periodo, ano))
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Erro ao atualizar período: {e}")
            return False
    
    def concluir_materia(self, materia_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("UPDATE materias SET status = 'concluida' WHERE id = ?", (materia_id,))
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Erro ao concluir matéria: {e}")
            return False
    
    def excluir_materia(self, materia_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("DELETE FROM materias WHERE id = ?", (materia_id,))
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Erro ao excluir matéria: {e}")
            return False