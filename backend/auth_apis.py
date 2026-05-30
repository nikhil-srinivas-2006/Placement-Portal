from flask_restful import Resource
from flask import request, jsonify, make_response
from flask_security import utils, auth_token_required, logout_user
from user_datastore import user_datastore
from database import db


class LoginUser(Resource):
    def post(self):
        login_cred = request.get_json()
        if not login_cred or not login_cred.get('username') or not login_cred.get('password'):
            res = {
                'message': 'Username and password is required'
            }
            return make_response(jsonify(res), 400)

        username = login_cred['username']
        password = login_cred['password']
        
        user = user_datastore.find_user(username=username)
        if not user:
            return make_response(jsonify({'message': 'User not found'}), 404)
        if not utils.verify_password(password, user.password):
            return make_response(jsonify({'message': 'Invalid password'}), 401)
        
        utils.login_user(user)
        auth_token = user.get_auth_token()
        
        res = {
            'message' : 'Login successful',
            'auth_token': auth_token,
            'user': {
                'username': user.username,
                'email': user.email,
                'roles': [role.name for role in user.roles]
            }
        }
        return make_response(jsonify(res), 200)
    
class LogoutUser(Resource):
    @auth_token_required
    def post(self):
        logout_user()
        return make_response(jsonify({'message': 'Logout Successful'}), 200)
    
class RegisterUser(Resource):
    def post(self):
        user_cred = request.get_json()
        if not user_cred or not user_cred.get('username') or not user_cred.get('password') or not user_cred.get('email') or not user_cred.get('role'):
            res = {
                'message': 'Username, Password and Email are required for registering user'
            }
            return make_response(jsonify(res), 400)
        
        if user_datastore.find_user(username=user_cred['username']):
            return make_response(jsonify({'message': 'Username already exists'}), 400)
        
        if user_datastore.find_user(email=user_cred['email']):
            return make_response(jsonify({'message': 'Email already exista'}), 400)
        
        username = user_cred['username']
        password = user_cred['password']
        email = user_cred['email']
        role = user_cred['role']
        role_data = user_datastore.find_role(role)
        user_datastore.create_user(
            username = username,
            password = password,
            email = email,
            roles=[role_data]
        )
        db.session.commit()
        return make_response(jsonify({'message': 'User registered successfuly'}), 200)