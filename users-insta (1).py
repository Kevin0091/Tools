import requests
import random
import threading
a1 = '\x1b[1;31m'  # أحمر
a3 = '\x1b[1;32m'  # أخضر
#~~~~~~~~~~~~~~#
token=input('token : ')
id=input('id : ')
#~~~~~~~~~~~~~~~#
print('\n')
print('~~~~~~~~~~~~~~~~~~~~~')
az='qwertyuioplkjhgfdsazxcvbnm0987654321'
zo='_.'
def yoko():
	while True:
		y1 = str("".join(random.choice(az)for x in range(1)))
		y2 = str("".join(random.choice(az)for x in range(1)))
		y3 = str("".join(random.choice(az)for x in range(1)))
		y4 = str("".join(random.choice(az)for x in range(1)))
		y5 = str("".join(random.choice(zo)for x in range(1)))
		user1=y1+y2+y1+y3+y5
		user2=y1+y5+y2+y5+y3
		user3=y5+y2+y1+y1+y4
		k=random.choice([user1,user2,user3])
		user=k
		
		
		
		
		url = 'https://i.instagram.com/api/v1/accounts/create/'
		he = {
		'Content-Length': '437',
		'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
		'Host': 'i.instagram.com',
		'Connection': 'Keep-Alive',
		'User-Agent': 'Instagram 6.12.1 Android (30/11; 480dpi; 1080x2298; HONOR; ANY-LX2; HNANY-Q1; qcom; en_IQ)',
		'Cookie': 'mid=Y16iBgABAAFggfUYwajggkGFz-hs',
		'Cookie2': '$Version=1',
		'Accept-Language': 'en-IQ, en-US',
		'X-IG-Connection-Type': 'WIFI',
		'X-IG-Capabilities': 'AQ==',
		'Accept-Encoding': 'gzip',}
				
		from uuid import uuid4
		da = {
		"email":"abdo1@gmail.com",
		"username":f"{user}",
		"password":"Aa123456"+user,
		"device_id":"android-"+str(uuid4()),
		"guid":str(uuid4()),
		}
		r = requests.post(url,headers=he,data=da).text
		if "username" in r:
			print(f'{a1}Bad username : {user}')
		elif "email_is_taken" in r:
			print(f'{a3}Good username : {user}')
			ink=f'''
		Hit User Instagram ✨❤️
		<•><•><•><•><•><•><•><•>
		user > @{user}
		<•><•><•><•><•><•><•><•>
		dev • @a4m_6'''
			tlg = (f'''https://api.telegram.org/bot{token}/sendMessage?chat_id={id}&text={ink}''')
			i = requests.post(tlg)
		
		else:
			print(f'{a1}Bad username : {user}')
threads = []
for i in range(6):  
    t = threading.Thread(target=yoko)
    threads.append(t)
    t.start()
for t in threads:
    t.join()