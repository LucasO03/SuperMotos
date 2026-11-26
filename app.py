import os

from dotenv import load_dotenv
from flask import Flask, redirect, render_template, url_for, request, flash
from flask_wtf.csrf import CSRFProtect

from db import execute_one, execute_query, execute_insert

from mysql.connector import Error

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY')

CSRFProtect(app)

@app.route("/")
def inicio():
    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/usuarios/listar")
def listar_usuarios():
    return render_template("usuarios/usuarios-listar.html")


@app.route("/usuarios/inserir")
def inserir_usuario():
    return render_template("usuarios/usuarios-form.html")


@app.route("/perfis/listar")
def listar_perfis():
    perfis = execute_query(
        'SELECT id_perfil, nome, descricao, criado_em FROM PERFIS ORDER BY nome',
        fetch=True
    )

    return render_template("perfis/perfis-listar.html", perfis=perfis)


@app.route("/perfis/inserir", methods=['GET', 'POST'])
def inserir_perfil():

    nome = ''
    descricao = ''

    if request.method == 'POST':

        nome = request.form.get('nome').strip()
        descricao = request.form.get('descricao').strip()

        try:
            novo_id = execute_insert(
                 'INSERT INTO perfis (nome, descricao) VALUES (%s, %s) ',
                 (nome, descricao)
            )

            flash(f'Perfil {nome} cadastrado com o ID: {novo_id}', 'success')

            return redirect(url_for('listar_perfis'))
        except Error as erro:
            if erro.errno == 1062:
                flash('Já existe um perfil com este nome', 'danger')
            else:
                raise

    return render_template("perfis/perfis-form.html", nome=nome, descricao=descricao)


@app.route("/produtos/listar")
def listar_produtos():
    return render_template("produtos/produtos-listar.html")


@app.route("/produtos/inserir")
def inserir_produto():
    return render_template("produtos/produtos-form.html")


@app.route("/vendas/listar")
def listar_vendas():
    return render_template("vendas/vendas-listar.html")


@app.route("/vendas/inserir")
def inserir_venda():
    return render_template("vendas/vendas-form.html")


if __name__ == "__main__":
    app.run(debug=True)
