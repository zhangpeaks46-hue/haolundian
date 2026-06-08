import os

class Settings:
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = os.environ.get("SECRET_KEY", "your-secret-key-here-change-in-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    # Vercel 使用 /tmp 目录存储文件（只读文件系统）
    DATABASE_URL: str = os.environ.get("DATABASE_URL", "sqlite:///./app.db")
    UPLOAD_DIR: str = os.environ.get("UPLOAD_DIR", "./uploads")
    MAX_FILE_SIZE: int = 20 * 1024 * 1024
    ALLOWED_EXTENSIONS: list = [".docx", ".pdf"]

settings = Settings()