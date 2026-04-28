from flask import Flask, render_template, request, redirect, url_for, flash
from database import Database
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui'
db = Database()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    cursos = db.get_cursos()
    materias = db.get_materias()
    periodo_info = db.get_periodo()
    return render_template('dashboard.html', cursos=cursos, materias=materias, periodo=periodo_info)

@app.route('/adicionar_curso', methods=['GET', 'POST'])
def adicionar_curso():
    if request.method == 'POST':
        nome = request.form['nome']
        instituicao = request.form['instituicao']
        duracao = request.form['duracao']
        
        if db.adicionar_curso(nome, instituicao, duracao):
            flash('Curso adicionado com sucesso!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Erro ao adicionar curso', 'error')
    
    return render_template('adicionar_curso.html')

@app.route('/adicionar_materia', methods=['GET', 'POST'])
def adicionar_materia():
    cursos = db.get_cursos()
    
    if request.method == 'POST':
        nome = request.form['nome']
        curso_id = request.form['curso_id']
        carga_horaria = request.form['carga_horaria']
        status = request.form['status']
        
        if db.adicionar_materia(nome, curso_id, carga_horaria, status):
            flash('Matéria adicionada com sucesso!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Erro ao adicionar matéria', 'error')
    
    return render_template('adicionar_materia.html', cursos=cursos)

@app.route('/editar_periodo', methods=['GET', 'POST'])
def editar_periodo():
    if request.method == 'POST':
        periodo = request.form['periodo']
        ano = request.form['ano']
        
        if db.atualizar_periodo(periodo, ano):
            flash('Período atualizado com sucesso!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Erro ao atualizar período', 'error')
    
    periodo_info = db.get_periodo()
    return render_template('editar_periodo.html', periodo=periodo_info)

@app.route('/materia/<int:materia_id>/concluir')
def concluir_materia(materia_id):
    if db.concluir_materia(materia_id):
        flash('Matéria concluída! Parabéns!', 'success')
    else:
        flash('Erro ao concluir matéria', 'error')
    return redirect(url_for('dashboard'))

@app.route('/excluir_materia/<int:materia_id>')
def excluir_materia(materia_id):
    if db.excluir_materia(materia_id):
        flash('Matéria excluída com sucesso!', 'success')
    else:
        flash('Erro ao excluir matéria', 'error')
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True)