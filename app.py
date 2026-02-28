from flask import Flask, render_template, redirect, url_for, request, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask_bcrypt import Bcrypt
import requests
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'chave_secreta_herdeiros_davi_2024'

# Configuração para SQLite (Cria o arquivo localmente)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///herdeiros.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# --- MODELOS (BANCO DE DADOS) ---

class Usuario(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), unique=True, nullable=False)
    senha = db.Column(db.String(255), nullable=False)
    # Relacionamento para acessar os scores do usuário
    scores = db.relationship('Ranking', backref='autor', lazy=True)

class Ranking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    pontuacao = db.Column(db.Integer, default=0)
    perfil_rei = db.Column(db.String(50))
    data_envio = db.Column(db.DateTime, default=datetime.utcnow)
    # No SQLite, referenciamos a tabela em minúsculo: 'usuario.id'
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)

@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(int(user_id))

# --- ROTAS DE NAVEGAÇÃO E LOGIN ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        nome = request.form.get('nome')
        senha = request.form.get('senha')
        senha_hash = bcrypt.generate_password_hash(senha).decode('utf-8')
        
        novo_usuario = Usuario(nome=nome, senha=senha_hash)
        try:
            db.session.add(novo_usuario)
            db.session.commit()
            flash('Conta criada com sucesso! Faça login.', 'success')
            return redirect(url_for('login'))
        except:
            db.session.rollback()
            flash('Nome de usuário já existe.', 'danger')
    return render_template('cadastro.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        nome = request.form.get('nome')
        senha = request.form.get('senha')
        usuario = Usuario.query.filter_by(nome=nome).first()
        
        if usuario and bcrypt.check_password_hash(usuario.senha, senha):
            login_user(usuario)
            return redirect(url_for('index'))
        else:
            flash('Login inválido. Verifique nome e senha.', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('index'))

# --- ROTAS DO QUIZ E RANKING ---

@app.route('/quiz')
@login_required
def quiz():
    return render_template('quiz.html')

@app.route('/enviar-quiz', methods=['POST'])
@login_required
def processar_quiz():
    respostas = {
        'amnom': request.form.get('amnom'),
        'tamar': request.form.get('tamar'),
        'absalao': request.form.get('absalao'),
        'adonias': request.form.get('adonias'),
        'salomao': request.form.get('salomao')
    }

    pontos = 0
    if respostas['amnom'] == 'justica': pontos += 20
    if respostas['tamar'] == 'acolhimento': pontos += 20
    if respostas['absalao'] == 'fuga': pontos += 20
    if respostas['adonias'] == 'autoridade': pontos += 20
    if respostas['salomao'] == 'sabedoria': pontos += 20

    perfil = "Rei Indeciso"
    if pontos >= 80: perfil = "Rei Sábio"
    elif pontos >= 50: perfil = "Rei Justo"
    elif pontos >= 30: perfil = "Rei Guerreiro"

    novo_score = Ranking(
        usuario_id=current_user.id,
        pontuacao=pontos,
        perfil_rei=perfil
    )
    
    db.session.add(novo_score)
    db.session.commit()

    flash(f'Quiz concluído! Seu perfil é: {perfil}', 'success')
    return redirect(url_for('ver_ranking'))

@app.route('/ranking')
def ver_ranking():
    # Busca os 10 melhores scores fazendo join com a tabela de usuários
    ranking_geral = db.session.query(Usuario.nome, Ranking.pontuacao, Ranking.perfil_rei)\
        .join(Ranking, Usuario.id == Ranking.usuario_id)\
        .order_by(Ranking.pontuacao.desc()).limit(10).all()
        
    return render_template('ranking.html', ranking=ranking_geral)

# --- ROTA DA API BÍBLICA ---

@app.route('/api/biblia/<passagem>')
def buscar_versiculo(passagem):
    url = f"https://bible-api.com/{passagem}" 
    
    try:
        resposta = requests.get(url)
        if resposta.status_code == 200:
            dados = resposta.json()
            return {
                "texto": dados.get('text', 'Trecho não encontrado.'),
                "referencia": dados.get('reference', passagem)
            }
        return {"texto": "Passagem não encontrada.", "referencia": passagem}
    except:
        return {"texto": "Erro ao conectar com a API Bíblica.", "referencia": passagem}

# --- INICIALIZAÇÃO DO SERVIDOR ---

if __name__ == '__main__':
    with app.app_context():
        db.create_all() # Cria o arquivo herdeiros.db e as tabelas automaticamente
    app.run(debug=True)