from datetime import timedelta

class Config:

    SQLALCHEMY_DATABASE_URI = "sqlite:///database.sqlite3"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = "20adb371206cff645b4616fac5ac8e1680a720a72f2cb188d2339285f2816b2c"
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=2)
    CACHE_TYPE = "RedisCache"
    CACHE_REDIS_HOST = "localhost"
    CACHE_REDIS_PORT = 6379
    CACHE_REDIS_DB = 0
    CACHE_DEFAULT_TIMEOUT = 300


