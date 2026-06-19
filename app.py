import hashlib
from os.path import exists

import base64

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


class Breach:
    def __init__(self):
        self._breach=False

class Encryption(Breach):
    def __init__(self):
        self.__cipher=None
        super().__init__()

    def key_generation(self,password):
        contant_salt=b'This_is_a_safe_vault'

        kdf=PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=contant_salt,
            iterations=100
        )

        raw_key=kdf.derive(password.encode())
        fernet_key=base64.urlsafe_b64encode(raw_key)

        self.__cipher=Fernet(fernet_key)
    
    def encrypt(self,data):
        if self.__cipher==None:
            print("Breach Detected!")
            self._breach=True

            raise ValueError("There is a breach as key is not generated yet and still tried by someone to open")
        
        else:
            return self.__cipher.encrypt(data.encode())
        
    def decrypt(self,data):
        if self.__cipher==None:
            print("Breach Detected!")
            self._breach=True

            raise ValueError("There is a breach as key is not generated yet and still tried by someone to open")
        
        else:
            return self.__cipher.decrypt(data).decode()        



class Note(Encryption):
    def __init__(self):
        self._loggedIn=False
        super().__init__()
    
    def logout(self):
        self._loggedIn=False

    def write(self,data):
        try:
            with open('note.txt','rb') as file:
                en_data=file.read()
        except:
            raw_data=data
        else:
            if(en_data):
                raw_data=self.decrypt(en_data)+'\n'+data+'\n'
            else:
                raw_data=data+'\n'

        with open('note.txt','wb') as file:
            try :
                file.write(self.encrypt(raw_data))
            except:
                return
        

    def read(self):
        try:
            with open('note.txt','rb') as file:
                decrypted_data=self.decrypt((file.read()))
                print(decrypted_data)
            print();

        except:
            print("You Don't Have a note, write something first~!")
        

    def exit(self):
        if(self._loggedIn==True):
            self.logout()
        else:
            print("Existing Application")



class Account_creation:
    def __init__(self):
        self.username=''
        super().__init__()

    def customisation(self):
        print("!~ Welcome new user ~!")
        self.username=input("Please Enter Yout Username : ")

        with open('password.txt','w') as file:
            file.write(hashlib.sha256(self.username.encode()).hexdigest())

        pw=input("Please Enter a password : ")
        with open('password.txt','a') as file:
            file.write('\n'+hashlib.sha256(pw.encode()).hexdigest())

        print("Account Created Successfully")
  


class Authentication(Account_creation,Note,Encryption,Breach):
    def __init__(self):
        super().__init__()
        
    def __check(self):
        if exists('password.txt'):
            with open('password.txt','r') as file:
                return file.read().strip().split()

        else:
            self.customisation()
            with open('password.txt','r') as file:
                return file.read().strip().split()
    
    def auth(self):
        flag=self.__check()
        password=''
        username=''
        print("TO ENTER THE VAULT ENTER YOUR USERNAME AND PASSWORD")
        while(True):
            username=input("Enter the username : ")
            uhash=hashlib.sha256(username.encode()).hexdigest()
               
            password=input("Enter a password : ")
            phash=hashlib.sha256(password.encode()).hexdigest()
            if flag[1]==phash and flag[0]==uhash: 
                break
            else : 
                print("Invalid Input ! Try Again")
        
        self._loggedIn=True

        self.key_generation(password)
        
        self.username=username
    


if __name__=='__main__':
    A=Authentication()
    A.auth()

    print(f"\n\nWelcome to the vault {A.username}\n")

    while(True):
        print('''What would you like to do ?
              1. Write
              2. Read
              3. Logout
              4. Exit
              5. Login
              ''')
        
        try:
            x=int(input("Enter operation number : "))
            if(x==1):
                if(A._loggedIn==True):
                    try:
                        n=int(input("How many line would you like to write : "))
                        data=[]
                        print("Write: ")
                        for i in range(n):
                            dis=input()
                            data.append(dis.strip())
                        A.write('\n'.join(data))
                        print("!~Done~!")
                    except:
                        print("Invalid Input")
                
                else:
                    print("Login to write")
                    A.auth()
            
            elif(x==2):
                if A._loggedIn==True :
                    A.read()
                
                else:
                    print("LogIn to read")
                    A.auth()

            elif(x==3):
                A.logout()
                print("Logged out succesfully")
            
            elif(x==4):
                print("Thank-you, For using Vault")
                A.exit()
                break
            
            elif(x==5):
                if A._loggedIn==True:
                    print("You are already logged In")
                else:
                    A.auth()
            
            else:
                print("This is an invalid input!")
                

        except:
            print("Invalid Operation Entered")
            continue

        if(A._breach==True) :
            print("DUE TO POSSIBILITY OF BREACH! APP EXITS")
            A.exit()
            break

    print("Thank-you for using notes")