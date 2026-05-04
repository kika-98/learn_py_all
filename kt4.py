class User:
    us_count = 0

    def __init__(self, name: str, login: str, password: str, grade: int):
        
        self._name = name
        self._login = login
        self._password = password
        self._grade = grade
        type(self).us_count += 1
    
    @property
    def name(self):       
        return self._name
    
    @name.setter
    def name(self, value):  
        self._name = value
    
    @property
    def login(self):          
        return self._login
    
    @login.setter
    def login(self, value):  
        print("Изменение логина запрещено")

    @property
    def password(self):          
        return "*" * len(self._password)
    @password.setter
    def password(self, value):  
        self._password = value

    @property
    def grade(self):   
        return "Нельзя"

    @grade.setter
    def grade(self, value):  
        print("Изменение рейтинга запрещено")
    def show_info(self):
        print(f"Name: {self.name}, Login: {self.login}")
 
    def __eq__(self, drugoy):
        return self._grade == drugoy._grade
    
    def __bt__(self, drugoy):
        return self._grade > drugoy._grade
    
    def __lt__(self, drugoy):
        return self._grade < drugoy._grade


class SuperUser(User):
    us_count = 0
    def __init__(self, name: str, login: str, password: str,role:str, grade: int ):
        super().__init__(name, login, password, grade)
        self._role = role   
    def show_info(self):
        print(f"Name: {self.name}, Login: {self.login}, Role: {self.role}")
    @property
    def role(self):       
        return self._role
    
    @role.setter
    def role(self, value: str):  
        self._role = value




user1 = User('Paul McCartney', 'paul', '1234', 3)
user2 = User('George Harrison', 'george', '5678', 2)
user3 = User('Richard Starkey', 'ringo', '8523', 3)
admin = SuperUser('John Lennon', 'john', '0000', 'admin', 5)

user1.show_info()
admin.show_info()
users = User.us_count
admins = SuperUser.us_count

print(f'Всего обычных пользователей: {users}')
print(f'Всего супер-пользователей: {admins}')

print(user1 < user2)
print(admin > user3)
print(user1 == user3)

user3.name = 'Ringo Star'
user1.password = 'Pa$$w0rd'

print(user3.name)
print(user2.password)
print(user2.login)

user2.login = 'geo'

print(user1.grade)
admin.grade = 10
