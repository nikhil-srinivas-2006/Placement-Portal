from datetime import datetime
from database import db 
from flask_security import UserMixin, RoleMixin

class User(db.Model, UserMixin):
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    active = db.Column(db.Boolean(), default=True)
    
    created_at = db.Column(db.DateTime,default=datetime.utcnow)
    fs_uniquifier = db.Column(db.String(255), unique=True, nullable=False)
    fs_token_uniquifier = db.Column(db.String(255), unique=True, nullable=False)
    
    
    roles = db.relationship('Role', secondary='user_role', backref=db.backref('users', lazy='dynamic'), cascade='all, delete')
    
    def __repr__(self):
        return f'<User {self.username}>'

class Role(db.Model, RoleMixin):
    __tablename__ = 'role'
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(150), unique=True, nullable=False)
    description = db.Column(db.String(200), nullable=False)
    
    def __repr__(self):
        return f'<Role {self.name}>'
    
class UserRole(db.Model):
    __tablename__ = 'user_role'
    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'), nullable=False)
    
    def __repr__(self):
        return f'<UserRole user_id={self.user_id} role_id = {self.role_id}>'
    
class StudentInfo(db.Model):
    __tablename__ = 'student_info'
    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    first_name = db.Column(db.String(150), nullable=False)
    last_name = db.Column(db.String(150), nullable=True)
    age = db.Column(db.Integer, nullable=False)
    college = db.Column(db.String(150), nullable=False)
    department = db.Column(db.String(150), nullable=False)
    about = db.Column(db.Text, nullable=True)
    
    def __repr__(self):
        return f'<StudentInfo {self.first_name} {self.last_name}>'
    
    user = db.relationship('User', backref='student_info')
    
class CompanyInfo(db.Model):
    __tablename__ = 'company_info'
    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    company_name = db.Column(db.String(150), nullable=False)
    industry = db.Column(db.String(150), nullable=False)
    location = db.Column(db.String(150), nullable=False)
    about = db.Column(db.Text, nullable=True)
    approved = db.Column(db.Boolean(), default=False)
    
    def __repr__(self):
        return f'<CompanyInfo {self.company_name}>'
    
    user = db.relationship('User', backref='company_info')
    
class Drives(db.Model):
    __tablename__ = 'drives'
    id = db.Column(db.Integer, primary_key = True)
    company_id = db.Column(db.Integer, db.ForeignKey('company_info.id'), nullable=False)
    job_title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(150), nullable=False)
    eligibility = db.Column(db.Text, nullable=False)
    salary = db.Column(db.String(150), nullable=True)
    active = db.Column(db.Boolean(), default=True)
    created_at = db.Column(db.DateTime,default=datetime.utcnow)
    
    def __repr__(self):
        return f'<JobPosting {self.job_title} at company_id {self.company_id}>'
    
    company = db.relationship('CompanyInfo', backref='drives')
    
class Application(db.Model):
    __tablename__ = 'application'
    id = db.Column(db.Integer, primary_key = True)
    student_id = db.Column(db.Integer, db.ForeignKey('student_info.id'), nullable=False)
    drive_id = db.Column(db.Integer, db.ForeignKey('drives.id'), nullable=False)
    status = db.Column(db.String(50), default='Pending')
    
    def __repr__(self):
        return f'<Application student_id={self.student_id} job_id={self.job_id} status={self.status}>'
    
    student = db.relationship('StudentInfo', backref='applications')
    job = db.relationship('Drives', backref='applications')