# def calculate_bill(amount):
#     if amount > 1000:
#         return amount - (amount * 10 / 100)
#     return amount


# print(calculate_bill(1500))


# def check_user(username,password):
#     if username == "admin" and password == "123":
#         return "admin"
#     elif username == "user" and password == "111":
#         return "user"
#     return None

# def login(username , password):
#     role = check_user(username,password)
#     if role == "admin":
#         return"welcome admin"
#     elif role == "user":
#         return"welcome user"   
    
    
# print(check_user("admin" , "123"))     



registered = []

def register(username):
    """
    Register a username if not already present.
    Returns True if registered, False if duplicate.
    """

    if username in registered:
        return False

    registered.append(username)
    return True




