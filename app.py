import os
from flask import Flask, render_template, redirect, url_for, flash, request
from flask_moment import Moment
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, FileField
from wtforms.validators import DataRequired, Length
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'static/uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app = Flask(__name__)

app.config['SECRET_KEY'] = 'kunci-rahasia-yang-sangat-aman' 
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/portfolio_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

moment = Moment(app)
db = SQLAlchemy(app)
login_manager = LoginManager(app)

login_manager.login_view = 'login' 
login_manager.login_message = 'Silakan login untuk mengakses halaman ini.'
login_manager.login_message_category = 'info'

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    name = db.Column(db.String(100), nullable=False, default='Admin')
    bio = db.Column(db.Text, nullable=True)
    photo = db.Column(db.String(100), nullable=True, default='default.jpg')

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)

class Project(db.Model):
    __tablename__ = 'projects'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    image = db.Column(db.String(100), nullable=True)
    link = db.Column(db.String(200), nullable=True)

class Skill(db.Model):
    __tablename__ = 'skills'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    level = db.Column(db.String(50), nullable=True) 
    icon = db.Column(db.String(100), nullable=True) 

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class ProfileForm(FlaskForm):
    name = StringField('Nama', validators=[DataRequired(), Length(min=3, max=100)])
    bio = TextAreaField('Bio')
    photo = FileField('Foto Profil (Opsional, 1:1 ratio disarankan)')
    submit = SubmitField('Update Profil')

class ProjectForm(FlaskForm):
    title = StringField('Judul Proyek', validators=[DataRequired(), Length(max=100)])
    description = TextAreaField('Deskripsi')
    image = FileField('Gambar Proyek (Opsional)')
    link = StringField('Link Proyek (Opsional)', validators=[Length(max=200)])
    submit = SubmitField('Simpan Proyek')

class SkillForm(FlaskForm):
    name = StringField('Nama Skill', validators=[DataRequired(), Length(max=100)])
    level = StringField('Level (cth: Expert)', validators=[Length(max=50)])
    icon = StringField('Icon (cth: fab fa-python)', validators=[Length(max=100)])
    submit = SubmitField('Simpan Skill')

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_picture(form_picture, folder, output_size=(400, 400)):
    if not form_picture:
        return None 

    if form_picture and allowed_file(form_picture.filename):
        filename = secure_filename(form_picture.filename)
        picture_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        
        form_picture.save(picture_path)
        return filename
    
    return None 

@app.route('/')
def index():
    # Ambil user (asumsi hanya ada 1 user/admin untuk portfolio ini)
    user = User.query.first()
    projects = Project.query.order_by(Project.id.desc()).all()
    skills = Skill.query.all()
    return render_template('index.html', user=user, projects=projects, skills=skills)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            flash('Login berhasil!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Login gagal. Cek username dan password.', 'danger')
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Anda telah logout.', 'success')
    return redirect(url_for('login'))

@app.route('/admin/dashboard')
@login_required
def dashboard():
    projects = Project.query.all()
    skills = Skill.query.all()
    return render_template('dashboard.html', projects=projects, skills=skills)

@app.route('/admin/profile', methods=['GET', 'POST'])
@login_required
def edit_profile():
    form = ProfileForm(obj=current_user) 
    if form.validate_on_submit():
        current_user.name = form.name.data
        current_user.bio = form.bio.data
        
        if form.photo.data:
            filename = save_picture(form.photo.data, app.config['UPLOAD_FOLDER'])
            if filename:
                current_user.photo = filename
        
        db.session.commit()
        flash('Profil berhasil diperbarui!', 'success')
        return redirect(url_for('edit_profile'))
    
    return render_template('profile_form.html', form=form)

@app.route('/admin/project/add', methods=['GET', 'POST'])
@login_required
def add_project():
    form = ProjectForm()
    if form.validate_on_submit():
        filename = save_picture(form.image.data, app.config['UPLOAD_FOLDER'])
        
        new_project = Project(
            title=form.title.data,
            description=form.description.data,
            link=form.link.data,
            image=filename
        )
        db.session.add(new_project)
        db.session.commit()
        flash('Proyek baru berhasil ditambahkan!', 'success')
        return redirect(url_for('dashboard'))
    return render_template('project_form.html', form=form, title="Tambah Proyek")

@app.route('/admin/project/edit/<int:project_id>', methods=['GET', 'POST'])
@login_required
def edit_project(project_id):
    project = Project.query.get_or_404(project_id)
    form = ProjectForm(obj=project) 
    
    if form.validate_on_submit():
        project.title = form.title.data
        project.description = form.description.data
        project.link = form.link.data
        
        if form.image.data:
            filename = save_picture(form.image.data, app.config['UPLOAD_FOLDER'])
            if filename:
                project.image = filename 
                
        db.session.commit()
        flash('Proyek berhasil diperbarui!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('project_form.html', form=form, title="Edit Proyek")

@app.route('/admin/project/delete/<int:project_id>', methods=['POST'])
@login_required
def delete_project(project_id):
    project = Project.query.get_or_404(project_id)
    if project.image:
        try:
            os.remove(os.path.join(app.config['UPLOAD_FOLDER'], project.image))
        except OSError:
            pass
            
    db.session.delete(project)
    db.session.commit()
    flash('Proyek berhasil dihapus!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/admin/skill/add', methods=['GET', 'POST'])
@login_required
def add_skill():
    form = SkillForm()
    if form.validate_on_submit():
        new_skill = Skill(
            name=form.name.data,
            level=form.level.data,
            icon=form.icon.data
        )
        db.session.add(new_skill)
        db.session.commit()
        flash('Skill baru berhasil ditambahkan!', 'success')
        return redirect(url_for('dashboard'))
    return render_template('skill_form.html', form=form, title="Tambah Skill")

@app.route('/admin/skill/edit/<int:skill_id>', methods=['GET', 'POST'])
@login_required
def edit_skill(skill_id):
    skill = Skill.query.get_or_404(skill_id)
    form = SkillForm(obj=skill) 
    
    if form.validate_on_submit():
        skill.name = form.name.data
        skill.level = form.level.data
        skill.icon = form.icon.data
        db.session.commit()
        flash('Skill berhasil diperbarui!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('skill_form.html', form=form, title="Edit Skill")

@app.route('/admin/skill/delete/<int:skill_id>', methods=['POST'])
@login_required
def delete_skill(skill_id):
    skill = Skill.query.get_or_404(skill_id)
    db.session.delete(skill)
    db.session.commit()
    flash('Skill berhasil dihapus!', 'success')
    return redirect(url_for('dashboard'))

@app.cli.command('init-db')
def init_db_command():
    """Membuat tabel database dan admin user pertama."""
    with app.app_context():
        db.create_all()
        if User.query.first() is None:
            admin_user = User(
                username='admin',
                name='Nama Admin'
            )
            admin_user.set_password('admin123') 
            db.session.add(admin_user)
            db.session.commit()
            print('Database telah diinisialisasi.')
            print('Admin user dibuat (username: admin, password: admin123)')
        else:
            print('Database sudah ada.')

if __name__ == '__main__':
    app.run(debug=True)