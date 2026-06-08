def registration(first_name,last_name,username,password):
    with open("data_base/first_name.txt","a") as f:
        f.write(first_name+"\n")
    with open("data_base/last_name.txt","a") as f:
        f.write(last_name+"\n")
    with open("data_base/username.txt","a") as f:
        f.write(username+"\n")
    with open("data_base/password.txt","a") as f:
        f.write(password+"\n")
    return 0

def get_all_profiles():
    all_profiles= []
    all_firstnames= []
    all_lastnames=[]
    all_usernames=[]
    all_passwords=[]
    with open("data_base/first_name.txt","r") as f:
        for line in f:
            all_firstnames.append(line)
    with open("data_base/last_name.txt", "r") as f:
        for line in f:
            all_lastnames.append(line)
    with open("data_base/username.txt", "r") as f:
        for line in f:
            all_usernames.append(line)
    with open("data_base/password.txt", "r") as f:
        for line in f:
            all_passwords.append(line)
    i=0
    while i<len(all_firstnames):
        mydict={"name":all_firstnames[i][:-1],"lastname":all_lastnames[i][:-1],
                "username":all_usernames[i][:-1],"password":all_passwords[i][:-1]}
        all_profiles.append(mydict)
        i+=1
    return all_profiles


def login(username,password):
    all_profiles=get_all_profiles()
    for profile in all_profiles:
        if profile["username"]==username and profile["password"]==password:
            return profile
    return 0

def exist(username):
    all_profiles=get_all_profiles()
    for profile in all_profiles:
        if profile["username"]==username:
            return True
    return False

while True:
    login_registration=input("would you like to register or login?R,L\n")
    if login_registration=="R":
        first_name=input("enter a first name\n")
        last_name=input("enter a last name\n")
        username=input("enter your username\n")
        if exist(username)==True:
            print("the username already exists")
            continue
        password=input("enter your password\n")
        repeat_password=input("repeat you password\n")
        if repeat_password != password:
            print("the passwords didn't match")
        else:
            registration(first_name,last_name,username,password)
            print("the registration was successful")
    else:
        username=input("enter your username\n")
        password=input("enter your password\n")
        user=login(username,password)
        if user !=0:
            print("welcome",user["name"])
        else:
            print("the username or the password is incorrect")
