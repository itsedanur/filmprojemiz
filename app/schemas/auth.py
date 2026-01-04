# --------------------------------------------------
# AUTH / USER SCHEMAS
# Kullanıcı kayıt, giriş ve token veri modelleri
# --------------------------------------------------
from pydantic import BaseModel, EmailStr
# ==================================================
# KULLANICI KAYIT (REGISTER) ŞEMASI
# ==================================================
class UserRegister(BaseModel):
    username: str # Kullanıcı adı (benzersiz olmalı)
    email: EmailStr # Email formatı otomatik doğrulanır
    password: str # Düz metin şifre (backend'de hashlenir)


# ==================================================
# KULLANICI GİRİŞ (LOGIN) ŞEMASI
# ==================================================
class UserLogin(BaseModel):
    email: EmailStr# Giriş için email
    password: str# Giriş için şifre

# ==================================================
# JWT TOKEN RESPONSE ŞEMASI
# ==================================================
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
