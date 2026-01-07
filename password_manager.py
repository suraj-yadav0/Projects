import json, hashlib, getpass, os, pyperclip, sys
from cryptography.fernet import Fernet


#Function to Hash Password
def hash_password(password):
    sha256 = hashlib.sha256()
    sha256.update(password.encode())
    return sha256.hexdigest()


#Function to Generate Key
def generate_key(master_password):
    return Fernet.generate_key()


#Initialize  Fernet cipher with provided key
def initialize_cipher(key):
    return Fernet(key)

#Function to encrypt a password
def encrypt_password(cipher, password):
    return cipher.encrypt(password.encode()).decode()


#Function to decrypt a password
def decrypt_password(cipher, encrypted_password):
    return cipher.decrypt(encrypted_password.encode()).decode()



# Function to register you.
def register(username, master_password):
   # Encrypt the master password before storing it
   hashed_master_password = hash_password(master_password)
   user_data = {'username': username, 'master_password': hashed_master_password}
   file_name = 'user_data.json'
   if os.path.exists(file_name) and os.path.getsize(file_name) == 0:
       with open(file_name, 'w') as file:
           json.dump(user_data, file)
           print("\n[+] Registration complete!!\n")
   else:
       with open(file_name, 'x') as file:
           json.dump(user_data, file)
           print("\n[+] Registration complete!!\n")