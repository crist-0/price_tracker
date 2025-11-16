import bcrypt
import jwt
from settings import settings
class Hash():
    def encode(self,passwd):
        salt = bcrypt.gensalt()

        hash_passwd = bcrypt.hashpw(passwd.encode('utf-8'),salt)
        # print(f" Hashed passwd {hash_passwd}\n")
        # print(f"In string fmt {hash_passwd.decode('utf-8')}")
        return hash_passwd.decode('utf-8')
    
    def verify(self,hashed_passwd,passwd):
        if bcrypt.checkpw(password=passwd.encode('utf-8'),hashed_password=hashed_passwd.encode('utf-8')):
            return True
        else:
            return False

class Jwt():
    def encode(self,payload):
        print("decoded ------------------------------- ********")
        encoded = jwt.encode(payload, settings.jwt_key , algorithm="HS256")
        return encoded
    
    def decode(self,encoded):
        decoded = jwt.decode(encoded, settings.jwt_key , algorithms="HS256")
        return decoded

hash = Hash()
token = Jwt()