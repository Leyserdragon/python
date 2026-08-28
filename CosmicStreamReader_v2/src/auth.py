# Credenciales solicitadas para esta versión.
USER = "Wiston Laines"
PASSWORD = "1234565789"
ADMIN_PASSWORD = "12345"

def check_user(username, password):
    return username.strip() == USER and password == PASSWORD

def check_admin(password):
    return password == ADMIN_PASSWORD
