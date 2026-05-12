class User:
    
    def __init__(self,username,paswword):
        self.username=username
        self.password=paswword

  
    
    def check_password(self, input_password):
       return self.password== input_password
            
        
u1 = User("alice", "secure123")
print(u1.check_password("secure123"))
print(u1.check_password("wrongpass"))



