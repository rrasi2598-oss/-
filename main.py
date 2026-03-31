#!/usr/bin/python
# -*- coding: utf-8 -*-
import os
import string
import random
from datetime import datetime
import subprocess

# Check and install required libraries
try:
    import requests
    import pyfiglet
except ImportError:
    print("🛠️ [SYSTEM] Installing missing libraries...")
    os.system("python -m pip install requests pyfiglet")
    import requests
    import pyfiglet

def generate_random_string(length):
    letters_and_digits = string.ascii_letters + string.digits
    return ''.join(random.choice(letters_and_digits) for i in range(length))

def copy_to_clipboard(text):
    try:
        # Termux clipboard command
        subprocess.run(['termux-clipboard-set'], input=text.encode('utf-8'), check=True)
        return True
    except Exception:
        return False

class InstaSingleCookie:
    def __init__(self):
        self.base_headers = {
            'host': 'www.instagram.com',
            'accept': '*/*',
            'accept-language': 'en-US,en;q=0.9',
            'content-type': 'application/x-www-form-urlencoded',
            'origin': 'https://www.instagram.com',
            'referer': 'https://www.instagram.com/',
            'sec-ch-ua': '"Chromium";v="122", "Not(A:Brand";v="24", "Brave";v="122"',
            'sec-ch-ua-mobile': '?1',
            'sec-ch-ua-platform': '"Android"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'sec-gpc': '1',
            'user-agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Mobile Safari/537.36',
            'x-ig-app-id': '936619743392459',
            'x-instagram-ajax': '1012029991',
            'x-requested-with': 'XMLHttpRequest',
        }

    def login_and_get_cookies(self, username, password):
        session = requests.Session()
        try:
            # Step 1: Initial request to get base cookies
            session.get('https://www.instagram.com/', headers={'user-agent': self.base_headers['user-agent']}, timeout=15)
            
            fresh_csrf = None
            for cookie in session.cookies:
                if cookie.name == 'csrftoken':
                    fresh_csrf = cookie.value
                    break
            
            req_headers = self.base_headers.copy()
            if fresh_csrf:
                req_headers['x-csrftoken'] = fresh_csrf
            else:
                req_headers['x-csrftoken'] = 'CW2Q00bvaKhSGobrrr0Q1U'
                
            data = {
                'enc_password': f'#PWD_INSTAGRAM_BROWSER:0:&:{password}',
                'optIntoOneTap': 'false',
                'queryParams': '{}',
                'trustedDeviceRecords': '{}',
                'username': username.strip(),
            }
            
            # Step 2: Login Request
            response = session.post('https://www.instagram.com/api/v1/web/accounts/login/ajax/', headers=req_headers, data=data, allow_redirects=True, timeout=30)
            
            if '"authenticated":true' in response.text:
                cookie_dict = {}
                for cookie in session.cookies:
                    cookie_dict[cookie.name] = cookie.value
                
                csrftoken = cookie_dict.get('csrftoken', '')
                datr = cookie_dict.get('datr', '')
                ig_did = cookie_dict.get('ig_did', '502AE80C-0CD0-4BAF-9268-AF2FE4C432AC')
                ps_l = cookie_dict.get('ps_l', '1')
                ps_n = cookie_dict.get('ps_n', '1')
                wd = cookie_dict.get('wd', '360x747')
                mid = cookie_dict.get('mid', '')
                ds_user_id = cookie_dict.get('ds_user_id', '')
                sessionid = cookie_dict.get('sessionid', '')
                
                if not datr:
                    datr = generate_random_string(24) 
                
                rur_val = cookie_dict.get('rur', '')
                if not rur_val:
                    timestamp = str(int(datetime.now().timestamp() * 1000))
                    hash_part = generate_random_string(64)
                    rur_val = f'SNB\\054{ds_user_id}\\054{timestamp}:01{hash_part}'
                else:
                     rur_val = rur_val.replace('"', '').replace(',', '\\054')
                
                insta_cookies = f'csrftoken={csrftoken}; datr={datr}; ig_did={ig_did}; ps_l={ps_l}; ps_n={ps_n}; wd={wd}; mid={mid}; ds_user_id={ds_user_id}; sessionid={sessionid}; rur="{rur_val}"'
                
                if ds_user_id != '':
                    return {'Username': username, 'Password': password, 'Cookies': insta_cookies, 'Status': 'Success'}
                else:
                    return {'Username': username, 'Password': password, 'Cookies': '', 'Status': 'Failed'}
                    
            elif '"authenticated":false' in response.text:
                return {'Username': username, 'Password': password, 'Cookies': '', 'Status': 'Failed'}
            else:
                return {'Username': username, 'Password': password, 'Cookies': '', 'Status': 'Checkpoint'}
        except Exception as e:
            print(f"\n🩸 [ERROR] Connection Issue: {e}")
            return None

    def main(self):
        os.system('clear' if os.name == 'posix' else 'cls')
        
        try:
            custom_fig = pyfiglet.Figlet(font='slant')
            print(custom_fig.renderText('rased-ig-cookis'))
        except Exception:
            print("rased-ig-cookis\n")
            
        print("🌺━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━🌺")
        print(" 🌌 Tool Name : Single Insta Cookie Extractor")
        print(" ⚡ Feature   : Termux Auto Clipboard Copy")
        print("🌺━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━🌺\n")
        
        username = input("👤 [INPUT] Enter Instagram Username : ")
        password = input("🔐 [INPUT] Enter Instagram Password : ")
        
        if not username or not password:
            print("\n⚠️ [ALERT] Username and Password cannot be empty!")
            return

        print('\n🚀 [START] Attempting login... Please wait.\n')
        
        result = self.login_and_get_cookies(username, password)
        
        if result:
            if result['Status'] == 'Success':
                output_str = f"{result['Username']}|{result['Password']}|{result['Cookies']}"
                
                print(f"✅ [SUCCESS] Login successful for: {username}\n")
                print("🍪 [OUTPUT FORMAT]: Username|Password|Cookies")
                print("-" * 60)
                print(output_str)
                print("-" * 60)
                
                # Attempt to copy to clipboard
                if copy_to_clipboard(output_str):
                    print("\n📋 [CLIPBOARD] Output has been automatically copied to your keyboard!")
                else:
                    print("\n⚠️ [CLIPBOARD] Auto-copy failed. Ensure 'Termux:API' app is installed on your phone.")
                    print("👉 You can manually select and copy the text inside the lines above.")
            
            elif result['Status'] == 'Checkpoint':
                print(f"🚧 [BLOCK] Account '{username}' requires Checkpoint/Verification login.")
            else:
                print(f"❌ [MISS] Failed to login. Wrong Username or Password for '{username}'.")

if __name__ == "__main__":
    app = InstaSingleCookie()
    app.main()