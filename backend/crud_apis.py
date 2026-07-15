from flask_restful import Resource
from flask import request, jsonify, make_response
from sqlalchemy import func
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

    def get(self, id=None):
        if not id:
            if(current_user.has_role('admin')):
                students = StudentInfo.query.all()
                res = [{
                    'id': student.id,
                    'name': f'{student.first_name} {student.last_name}',
                    'college': student.college,
                    'department': student.department,
                    'age': student.age,
                    'cgpa': student.cgpa,
                    'skills': student.skills,
                    'about': student.about
                }for student in students]
                
                return make_response(jsonify(res),200)
            
            student = StudentInfo.query.filter_by(user_id=current_user.id).first()
            if not student:
                return make_response(jsonify({'message': 'Student Profile not set'}), 404)
        else:
            student = StudentInfo.query.filter_by(id=id).first()
        res = {
            'first_name': student.first_name,
            'last_name': student.last_name,
            'age': student.age,
            'college': student.college,
            'department': student.department,
            'cgpa': student.cgpa,
            'skills': student.skills,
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
        
        info = StudentInfo(
            first_name = student['first_name'],
            user_id = current_user.id,
            last_name = student.get('last_name'),
            age = student['age'],
            college = student['college'],
            department = student['department'],
            cgpa = student['cgpa'],
            skills = student.get('skills'),
            about = student.get('about')
        )
        db.session.add(info)
        db.session.commit()
        return make_response(jsonify({'message': 'Info updated successfully'}), 201)
    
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
        student.cgpa = data.get('cgpa', student.cgpa)
        student.skills = data.get('skills', student.skills)
        
        db.session.commit()
        return make_response(jsonify({'message': 'Profile updated successfully'}), 200)
    
    
    
    
    
class Company_info(Resource):
    method_decorators = {
        'get': [auth_token_required],
        'post': [auth_token_required, roles_accepted('company')],
        'put': [auth_token_required, roles_accepted('company', 'admin')]
    }

    def get(self):
        if(current_user.has_role('admin')):
            companies = CompanyInfo.query.all()
            res = [{
                'id': company.id,
                'name': f'{company.company_name}',
                'industry': company.industry,
                'location': company.location,
                'about': company.about,
                'approved': company.approved
            }for company in companies]
            
            return make_response(jsonify(res), 200)
        
        company = CompanyInfo.query.filter_by(user_id=current_user.id).first()
        if not company:
            return make_response(jsonify({'message': 'Company does not exist'}), 404)
            
        res = {
            'name': f'{company.company_name}',
            'industry': company.industry,
            'location': company.location,
            'about': company.about,
            'approved': company.approved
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
            return make_response(jsonify({'message': 'Info updated successfully'}), 201)
        else:
            return make_response(jsonify({'message': 'User is not a company'}), 403)
    
    def put(self):

        data = request.get_json()
        if current_user.has_role('company'):
            company = CompanyInfo.query.filter_by(user_id=current_user.id).first()
        else:
            company = CompanyInfo.query.filter_by(id=data['company_id']).first()
        
        if not company:
            return make_response(jsonify({'message': 'Company profile not set'}), 400)
        
        company.company_name = data.get('company_name', company.company_name)
        company.industry = data.get('industry', company.industry)
        company.location = data.get('location', company.location)
        company.about = data.get('about', company.about)
        company.approved = data.get('approved', company.approved)
        
        db.session.commit()
        return make_response(jsonify({'message': 'Profile updated successfully'}), 200)
    
    
    
class Drive_info(Resource):
    method_decorators = {
        'get': [auth_token_required],
        'post': [auth_token_required, roles_accepted('company')],
        'put': [auth_token_required, roles_accepted('company')]
    }
    
    def get(self, drive_id=None):
        if drive_id is not None:
            drives = Drives.query.get(drive_id)
            return make_response(jsonify({
                'id': drives.id,
                'company_name': drives.company.company_name,
                'about': drives.company.about,
                'industry': drives.company.industry,
                'job_title': drives.job_title,
                'location': drives.location,
                'eligibility': drives.eligibility,
                'salary': drives.salary,
                'description': drives.description,
                'deadline': drives.deadline,
                'active': drives.active
            }), 200)
        else:
            if current_user.has_role('admin') or current_user.has_role('student'):
                drives = Drives.query.all()
            else:
                company = CompanyInfo.query.filter_by(user_id=current_user.id).first()
                drives = Drives.query.filter_by(company_id=company.id).all()
        res = [{
            'id': drive.id,
            'company_name': drive.company.company_name,
            'job_title': drive.job_title,
            'location': drive.location,
            'eligibility': drive.eligibility,
            'salary': drive.salary,
            'description': drive.description,
            'active': drive.active
        } for drive in drives]
        return make_response(jsonify(res), 200)
    
    def post(self):
        new_drive = request.get_json()
        company_profile = CompanyInfo.query.filter_by(user_id=current_user.id).first()
        
        if not company_profile:
            return make_response(jsonify({'message': 'Please complete your company profile first'}), 400)
        drive = Drives(
            company_id = company_profile.id, 
            job_title = new_drive.get('job_title'),
            description = new_drive.get('description'),
            location = new_drive.get('location'),
            eligibility = new_drive.get('eligibility'),
            deadline = new_drive.get('deadline'),
            salary = new_drive.get('salary')
        )
        db.session.add(drive)
        db.session.commit()
        return make_response(jsonify({'message': 'Drive added successfully'}), 200)
    
    def put(self, drive_id):
        if not drive_id:
            return make_response(jsonify({'message': 'Drive Id needed'}), 404)
        drive = Drives.query.filter_by(id=drive_id).first()
        if not drive:
            return make_response(jsonify({'message': 'This drive does not exist'}), 404)
        else:
            drive.active = False
            db.session.commit()
            return make_response(jsonify({'message': 'Drive Ended Successfuly'}), 200)
    
    
    
    
class Application_info(Resource):
    method_decorators = {
        'get': [auth_token_required],
        'post': [auth_token_required, roles_accepted('student')],
        'put': [auth_token_required, roles_accepted('company')],
        'delete': [auth_token_required, roles_accepted('student')]
    }
    
    def get(self, drive_id=None, application_id=None):
        if(current_user.has_role('student')):
            student = StudentInfo.query.filter_by(user_id=current_user.id).first()
            if student:
                data = Application.query.filter_by(student_id=student.id).all()
 
        else:
            if drive_id:
                data = Application.query.filter_by(drive_id=drive_id).all()
            if application_id:
                data = Application.query.filter_by(id=application_id).all()
        if not data:
            lis = []
            return make_response(jsonify(lis), 404)
        
        res = [{
            'id': application.id,
            'drive_id': application.drive_id,
            'student_id': application.student_id,
            'student_name': f'{application.student.first_name} {application.student.last_name}',
            'college': application.student.college,
            'cgpa': application.student.cgpa,
            'status': application.status,
            'company_name': application.job.company.company_name,
            'job_title': application.job.job_title,
            'location': application.job.location
        }for application in data]
        return make_response(jsonify(res), 200)
    
    def post(self):
        drive = request.get_json()
        if not drive.get('drive_id'):
            return make_response(jsonify({'message': 'Drive id not passed'}), 400)
            
        student_profile = StudentInfo.query.filter_by(user_id=current_user.id).first()
        
        if not student_profile:
            return make_response(jsonify({'message': 'Please complete your student profile first'}), 400)
        
        data = Application.query.filter_by(student_id=student_profile.id, drive_id=drive['drive_id']).first()
        
        if data:
            return make_response(jsonify({'message': 'Already applied for the drive'}), 400)
        
        application = Application(
            student_id = student_profile.id, 
            drive_id = drive['drive_id']
        )
        db.session.add(application)
        db.session.commit()
        return make_response(jsonify({'message': 'Applied to drive successfully'}), 200)
    
    
    
    def put(self, application_id):
        if not application_id:
            return make_response(jsonify({'message': 'Application Id needed'}), 404)
        data = request.get_json()
        if not data:
            return make_response(jsonify({'message': 'Application Status not passed'}), 404)
        application = Application.query.filter_by(id = application_id).first()
        if not application:
            return make_response(jsonify({'message': 'Application does not exist'}), 404)

        application.status = data['status']
        db.session.commit()
        return make_response(jsonify({'message': 'Status Updated'}), 200)
    
    
    def delete(self):
        data = request.get_json()
        if not data.get('application_id'):
            return make_response(jsonify({'message': 'Application Id not passed'}), 400)
        
        application = Application.query.filter_by(id=data['application_id']).first()
        if not application:
            return make_response(jsonify({'message': 'Application does not exist'}), 404)
        
        student = StudentInfo.query.filter_by(user_id=current_user.id).first()

        if application.student_id != student.id:
            return make_response(jsonify({'message': 'Unauthorized'}),403)
        
        db.session.delete(application)
        db.session.commit()

        return make_response(jsonify({'message': 'Application withdrawn successfully'}), 200)
    
    
    
class Statistics(Resource):
    method_decorators = {
        'get': [auth_token_required]
    }    
    def get(self):
        students = StudentInfo.query.count()
        companies = CompanyInfo.query.count()
        approved_companies = CompanyInfo.query.filter_by(approved=True).count()
        drives = Drives.query.count()
        active_drives = Drives.query.filter_by(active=True).count()
        closed_drives = Drives.query.filter_by(active=False).count()
        applications = Application.query.count()
        pending = Application.query.filter_by(status='Pending').count()
        accepted = Application.query.filter_by(status='Accepted').count()
        rejected = Application.query.filter_by(status='Rejected').count()
        
        highest_salary = db.session.query(func.max(Drives.salary)).scalar()
        average_salary = db.session.query(func.avg(Drives.salary)).scalar()
        
        company_stats = (
            db.session.query(
                CompanyInfo.company_name,
                func.count(Drives.id).label("drive_count")
            )
            .join(Drives, CompanyInfo.id == Drives.company_id)
            .group_by(CompanyInfo.company_name)
            .all()
        )
        company_data = [
            {
                "name": name,
                "drives": drive_count
            }
            for name, drive_count in company_stats
        ]

        return make_response(jsonify({
            "students": students,
            "companies": companies,
            "approved_companies": approved_companies,
            "drives": drives,
            "active_drives": active_drives,
            "closed_drives": closed_drives,
            "applications": applications,
            "pending": pending,
            "accepted": accepted,
            "rejected": rejected,
            "highest_salary": highest_salary,
            "average_salary": round(average_salary, 2),
            "company_stats": company_data
        }), 200)