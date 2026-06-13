from flask_restful import Resource
from flask import request, jsonify, make_response
from flask_security import auth_token_required, current_user, roles_accepted
from user_datastore import user_datastore
from database import db
from models import StudentInfo, CompanyInfo, Drives, Application



class Student_info(Resource):
    method_decorators = {
        'get': [auth_token_required],
        'post': [auth_token_required, roles_accepted('student')],
        'put': [auth_token_required, roles_accepted('student')]
    }

    def get(self):
        
        if(current_user.has_role('admin')):
            students = StudentInfo.query.all()
            res = [{
                'id': student.id,
                'name': f'{student.first_name} {student.last_name}',
                'college': student.college,
                'department': student.department,
                'age': student.age
            }for student in students]
            
            return make_response(jsonify(res),200)
        
        student = StudentInfo.query.filter_by(user_id=current_user.id).first()
        if not student:
            return make_response(jsonify({'message': 'Student does not exist'}), 404)
            
        res = {
            'name': f'{student.first_name} {student.last_name}',
            'age': student.age,
            'college': student.college,
            'department': student.department,
            'about': student.about
        }
        return make_response(jsonify(res), 200)
    
    def post(self):

        student = request.get_json()
        user = user_datastore.find_user(id=current_user.id)
        
        if not user:
            return make_response(jsonify({'message': 'User does not exist'}), 404)
            
        exists = StudentInfo.query.filter_by(user_id=current_user.id).first()
        if exists:
            return make_response(jsonify({'message': 'Student details already exist'}), 400)
        
        if user.roles[0].name == 'student':
            info = StudentInfo(
                first_name = student['first_name'],
                user_id = current_user.id,
                last_name = student.get('last_name'),
                age = student['age'],
                college = student['college'],
                department = student['department'],
                about = student.get('about')
            )
            db.session.add(info)
            db.session.commit()
            return make_response(jsonify({'message': 'Info updated successfully'}), 200)
        else:
            return make_response(jsonify({'message': 'User is not a student'}), 403)
    
    def put(self):

        data = request.get_json()
        student = StudentInfo.query.filter_by(user_id=current_user.id).first()
        
        if not student:
            return make_response(jsonify({'message': 'Student profile not set'}), 400)
        
        student.first_name = data.get('first_name', student.first_name)
        student.last_name = data.get('last_name', student.last_name)
        student.age = data.get('age', student.age)
        student.college = data.get('college', student.college)
        student.department = data.get('department', student.department)
        student.about = data.get('about', student.about)
        
        db.session.commit()
        return make_response(jsonify({'message': 'Profile updated successfully'}), 200)
    
    
    
    
    
class Company_info(Resource):
    method_decorators = {
        'get': [auth_token_required],
        'post': [auth_token_required, roles_accepted('company')],
        'put': [auth_token_required, roles_accepted('company')]
    }

    def get(self):
        if(current_user.has_role('admin')):
            companies = CompanyInfo.query.all()
            res = [{
                'id': company.id,
                'name': f'{company.company_name}',
                'industry': company.industry,
                'location': company.location,
                'approved': company.approved
            }for company in companies]
            
            return make_response(jsonify(res), 200)
        
        company = CompanyInfo.query.filter_by(user_id=current_user.id).first()
        if not company:
            return make_response(jsonify({'message': 'Company does not exist'}), 404)
            
        res = {
            'Name': f'{company.company_name}',
            'Industry': company.industry,
            'Location': company.location,
            'About': company.about
        }
        return make_response(jsonify(res), 200)
    
    def post(self):

        company = request.get_json()
        user = user_datastore.find_user(id=current_user.id)
        
        if not user:
            return make_response(jsonify({'message': 'User does not exist'}), 404)
            
        exists = CompanyInfo.query.filter_by(user_id=current_user.id).first()
        if exists:
            return make_response(jsonify({'message': 'Company details already exist'}), 400)
        
        if user.roles[0].name == 'company':
            info = CompanyInfo(
                company_name = company['company_name'],
                user_id = current_user.id,
                industry = company['industry'],
                location = company['location'],
                about = company.get('about')
            )
            db.session.add(info)
            db.session.commit()
            return make_response(jsonify({'message': 'Info updated successfully'}), 200)
        else:
            return make_response(jsonify({'message': 'User is not a company'}), 403)
    
    def put(self):

        data = request.get_json()
        company = CompanyInfo.query.filter_by(user_id=current_user.id).first()
        
        if not company:
            return make_response(jsonify({'message': 'Company profile not set'}), 400)
        
        company.company_name = data.get('company_name', company.company_name)
        company.industry = data.get('industry', company.industry)
        company.location = data.get('location', company.location)
        company.about = data.get('about', company.about)
        
        db.session.commit()
        return make_response(jsonify({'message': 'Profile updated successfully'}), 200)
    
    
    
class Drive_info(Resource):
    method_decorators = {
        'get': [auth_token_required],
        'post': [auth_token_required, roles_accepted('company')],
        'put': [auth_token_required, roles_accepted('company')]
    }
    
    def get(self):
        if(current_user.has_role('company')):
            company_profile = CompanyInfo.query.filter_by(user_id=current_user.id).first()
            drives = Drives.query.filter_by(company_id=company_profile.id).all()
        else:
            drives = Drives.query.all()
        if not drives:
            return make_response(jsonify({'message': 'No drives currently posted'}), 404)
        
        res = []
        for drive in drives:
            new_drive = {
                'id': drive.id,
                'company_name': drive.company.company_name,
                'job_title': drive.job_title,
                'description': drive.description,
                'location': drive.location,
                'eligibility': drive.eligibility,
                'salary': drive.salary,
                'active': drive.active
            }
            res.append(new_drive)
        return make_response(jsonify(res), 200)
    
    def post(self):
        new_drive = request.get_json()
        
        # 1. Find the actual company profile for this logged-in user
        company_profile = CompanyInfo.query.filter_by(user_id=current_user.id).first()
        
        # 2. Prevent crash if they haven't set up their profile yet
        if not company_profile:
            return make_response(jsonify({'message': 'Please complete your company profile first'}), 400)

        # 3. Use company_profile.id, NOT current_user.id
        drive = Drives(
            company_id = company_profile.id, 
            job_title = new_drive.get('job_title'),
            description = new_drive.get('description'),
            location = new_drive.get('location'),
            eligibility = new_drive.get('eligibility'),
            salary = new_drive.get('salary')
        )
        db.session.add(drive)
        db.session.commit()
        return make_response(jsonify({'message': 'Drive added successfully'}), 200)
    
    
    
    
class Application_info(Resource):
    method_decorators = {
        'get': [auth_token_required],
        'post': [auth_token_required, roles_accepted('student')]
    }
    
    def get(self):
        student = request.get_json()
        if not student.get('student_id'):
            if not student.get('drive_id'):
                data = Application.query.all()
            else:
                data = Application.query.filter_by(drive_id=student['drive_id']).all()
        else:
            data = Application.query.filter_by(student_id=student['student_id']).all()
        if not data:
            return make_response(jsonify({'message': 'No applications found'}), 404)
        
        res = []
        for application in data:
            new_application = {
                'Student name': f'{application.student.first_name} {application.student.last_name}',
                'Age': application.student.age,
                'College': application.student.college,
                'Department': application.student.department,
                'About': application.student.about,
                'Job Title': application.job.job_title
            }
            res.append(new_application)
        return make_response(jsonify(res), 200)
    
    def post(self):
        drive = request.get_json()
        if not drive.get('drive_id'):
            return make_response(jsonify({'message': 'Drive id not passed'}), 400)
            
        # 1. Find the actual student profile for this user
        student_profile = StudentInfo.query.filter_by(user_id=current_user.id).first()
        
        if not student_profile:
            return make_response(jsonify({'message': 'Please complete your student profile first'}), 400)
        
        # 2. Check using student_profile.id
        data = Application.query.filter_by(student_id=student_profile.id, drive_id=drive['drive_id']).first()
        
        if data:
            return make_response(jsonify({'message': 'Already applied for the drive'}), 400)
        
        # 3. Insert using student_profile.id
        application = Application(
            student_id = student_profile.id, 
            drive_id = drive['drive_id']
        )
        db.session.add(application)
        db.session.commit()
        return make_response(jsonify({'message': 'Applied to drive successfully'}), 200)
        