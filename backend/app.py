from flask import Flask, request, jsonify
from flask_restful import Api
from flask_cors import CORS

from config import Config
from database import db, security
from user_datastore import user_datastore

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    
    security.init_app(app, user_datastore)
    api = Api(app)
    
    return app, api

def init_db(app):
    with app.app_context():
        db.create_all()
        
        admin_role = user_datastore.find_or_create_role(name='admin', description='Admin Role')
        student_role = user_datastore.find_or_create_role(name='student', description='Student Role')
        company_role = user_datastore.find_or_create_role(name='company', description='Company Role')
        
        admin_user = user_datastore.find_user(username='admin')
        if not admin_user:
            user_datastore.create_user(
                username='admin',
                email='admin@gmail.com',
                password='admin',
                roles=[admin_role]
            )
        
        if not user_datastore.find_user(username='student1'):
            user_datastore.create_user(
                username='student1',
                email='student1@gmail.com',
                password='student1',
                roles=[student_role]
            )
        
        if not user_datastore.find_user(username='company1'):
            user_datastore.create_user(
                username='company1',
                email='company1@gmail.com',
                password='company1',
                roles=[company_role]
            )

        db.session.commit()

app, api = create_app()
CORS(app)
app.app_context().push()

from auth_apis import LoginUser, LogoutUser, RegisterUser

api.add_resource(LoginUser, '/api/login')
api.add_resource(LogoutUser, '/api/logout')
api.add_resource(RegisterUser, '/api/register')

from crud_apis import Student_info, Company_info, Drive_info, Application_info, Statistics

api.add_resource(Student_info, '/api/student/info', '/api/student/info/<int:id>')
api.add_resource(Company_info, '/api/company/info')
api.add_resource(Drive_info, '/api/drive/info', '/api/drive/info/<int:drive_id>')
api.add_resource(Application_info, '/api/application/info', '/api/application/info/<int:drive_id>', '/api/application/<int:application_id>')
api.add_resource(Statistics, '/api/statistics')

if __name__ == '__main__':
    init_db(app)
    app.run(debug=True)