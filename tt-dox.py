import requests

def get_info(username):
    
    url = f"https://api.tiktok.com/user/info?username={username}"
    
    
    response = requests.get(url)
    
    
    if response.status_code == 200:
        
        data = response.json()
        
        
        user_id = data.get("user_id")
        ip_address = data.get("ip_address")
        name = data.get("name")
        email = data.get("email")
        
        
        return user_id, ip_address, name, email
    else:
        return None, None, None, None


username = input("Enter the user's alias : ")
user_id, ip_address, name, email = get_info(username)

if user_id:
    print(f"User: {username}")
    print(f"ID: {user_id}")
    print(f"IP: {ip_address}")
    print(f"Name: {name}")
    print(f"Email: {email}")
else:
    print("Информация не найдена.")
