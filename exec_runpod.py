import os
import subprocess
import time
import json
import socket
import threading
import re
from dotenv import set_key
from colorama import Fore, Style

# ================== CONFIG ==================
TUNNEL = "CLOUDFLARED"   # "NGROK" | "HRZN" | "CLOUDFLARED" | "LOCAL"
TOKEN = "YOUR_NGROK_OR_HRZN_TOKEN"   # Only needed for ngrok/hrzn
REGION = "ap"            # For ngrok ("ap", "us", "eu", etc.)
PORT = 18888
CLEAR_CONSOLE = True
# ============================================

os.chdir("/workspace/ML_Program")

# Set ENV
set_key(".env", "SAMPLE_MODE", "")

print(f"{Fore.CYAN}> Setting up tunnel...{Style.RESET_ALL}")

public_url = None

# ---------- NGROK ----------
if TUNNEL.upper() == "NGROK":
    from pyngrok import conf, ngrok
    MyConfig = conf.PyngrokConfig()
    MyConfig.auth_token = TOKEN
    MyConfig.region = REGION
    conf.set_default(MyConfig)
    ngrok_conn = ngrok.connect(PORT)
    public_url = ngrok_conn.public_url

# ---------- HRZN ----------
elif TUNNEL.upper() == "HRZN":
    subprocess.run("rm -rf url.txt", shell=True)
    subprocess.run(f"hrzn login {TOKEN}", shell=True)
    subprocess.Popen(f"hrzn tunnel http://localhost:{PORT} >> url.txt 2>&1 &", shell=True)
    time.sleep(5)
    with open("url.txt", "r") as f:
        for line in f:
            match = re.search(r"https://[a-zA-Z0-9\\-]+\\.hrzn\\.run", line)
            if match:
                public_url = match.group(0)
                break

# ---------- CLOUDFLARED ----------
elif TUNNEL.upper() == "CLOUDFLARED":
    subprocess.run("pkill -f cloudflared", shell=True)  # kill if already running
    subprocess.Popen(f"cloudflared tunnel --url http://localhost:{PORT} --no-autoupdate > url.txt 2>&1 &", shell=True)
    time.sleep(5)
    with open("url.txt", "r") as f:
        for line in f:
            match = re.search(r"https://[a-z0-9\-]+\.trycloudflare\.com", line)
            if match:
                public_url = match.group(0)
                break

# ---------- LOCAL TUNNEL ----------
elif TUNNEL.upper() == "LOCAL":
    subprocess.run("pkill -f lt", shell=True)
    subprocess.Popen(f"lt --port {PORT} > url.txt 2>&1 &", shell=True, executable="/bin/bash")
    time.sleep(5)
    with open("url.txt", "r") as f:
        for line in f:
            match = re.search(r"https://[a-z0-9\-]+\.loca\.lt", line)
            if match:
                public_url = match.group(0)
                break

if not public_url:
    raise RuntimeError("❌ Failed to create tunnel URL!")

# Update .env with both localhost + tunnel
set_key(".env", "ALLOWED_ORIGINS", json.dumps([
    f"http://127.0.0.1:{PORT}",
    public_url
]))

def wait_for_server():
    while True:
        time.sleep(0.5)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('127.0.0.1', PORT))
        if result == 0:
            break
        sock.close()
    if CLEAR_CONSOLE:
        os.system("clear")
    print("--------- SERVER READY! ---------")
    print("Your server is available at:")
    print(public_url)
    print("---------------------------------")

threading.Thread(target=wait_for_server, daemon=True).start()

# ================== START SERVER ==================
subprocess.run("./ML_Program", shell=True)
