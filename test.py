import bcrypt

password = "@#%Haven20671"

hashedPassword = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

print(hashedPassword)
