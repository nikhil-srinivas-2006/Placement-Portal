class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///security.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECURITY_PASSWORD_SALT = 'my_project'
    SECRET_KEY = 'hello'