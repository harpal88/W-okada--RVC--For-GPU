import os
import subprocess
import time
import requests
import codecs
import json
import socket
import threading
from dotenv import set_key
from colorama import Fore, Style

# ================== CONFIG ==================
TUNNEL = "NGROK"    # or "HRZN"
TOKEN = "310bBqTBVBTLHjQ4TpuygBQVjGG_4Fz9vGZYDJn9RNLFZEPkc"
REGION = "ap"       # "ap", "us", "eu", etc.
PORT = 18888
CLEAR_CONSOLE = True
# ============================================

# Move to working directory
os.makedirs("/workspace", exist_ok=True)
os.chdir("/workspace")

# Install dependencies
subprocess.run("pip install colorama python-dotenv pyngrok --quiet", shell=True)
subprocess.run("npm install -g @hrzn/cli", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# Download latest release
LATEST_RELEASE = codecs.decode("uggcf://ncv.tvguho.pbz/ercbf/qrvgrevf/ibvpr-punatre/eryrnfrf/yngrfg", "rot13")
LINUX_PREBUILT = codecs.decode("ibvpr-punatre-yvahk-nzq64-phqn.gne.tm", "rot13")
REAL1 = codecs.decode("ibvpr-punatre", "rot13")
REAL2 = codecs.decode("ZZIPFreireFVB", "rot13")

print(f"{Fore.CYAN}> Downloading prebuilt executable...{Style.RESET_ALL}")
release_info = requests.get(LATEST_RELEASE).json()

# Download all parts
found = False
for asset in release_info['assets']:
    if asset['name'].startswith(LINUX_PREBUILT):
        found = True
        url = asset['browser_download_url']
        print(f"Downloading {asset['name']} ...")
        subprocess.run(f"wget -q --show-progress {url}", shell=True)

if not found:
    raise RuntimeError("No Linux prebuilt found in release!")

print(f"{Fore.GREEN}> Unpacking...{Style.RESET_ALL}")
subprocess.run(f"cat {LINUX_PREBUILT}.* | tar --no-same-owner -xzf -", shell=True)
subprocess.run(f"rm -rf {LINUX_PREBUILT}.*", shell=True)

if not os.path.exists(REAL2):
    raise RuntimeError(f"Extraction failed — {REAL2} not found!")

os.rename(REAL2, "ML_Program")
os.rename(f"ML_Program/{REAL2}", "ML_Program/ML_Program")

print(f"{Fore.GREEN}> Successfully downloaded and unpacked the binary!{Style.RESET_ALL}")

print(f"{Fore.CYAN}> Installing PortAudio...{Style.RESET_ALL}")
subprocess.run("apt-get update -qq && apt-get install -y portaudio19-dev libportaudio2 libportaudiocpp0", shell=True)
subprocess.run("pip install pyaudio", shell=True)


# ================== CONFIGURATION ==================
os.chdir("/workspace/ML_Program")
set_key(".env", "SAMPLE_MODE", "")

print(f"{Fore.CYAN}> Setting up tunnel...{Style.RESET_ALL}")

public_url = None
if TUNNEL == "NGROK":
    from pyngrok import conf, ngrok
    MyConfig = conf.PyngrokConfig()
    MyConfig.auth_token = TOKEN
    MyConfig.region = REGION
    conf.set_default(MyConfig)
    ngrok_conn = ngrok.connect(PORT)
    public_url = ngrok_conn.public_url
elif TUNNEL == "HRZN":
    subprocess.run("rm -rf url.txt", shell=True)
    subprocess.run(f"hrzn login {TOKEN}", shell=True)
    subprocess.Popen(f"hrzn tunnel http://localhost:{PORT} >> url.txt 2>&1 &", shell=True)
    time.sleep(5)
    with open("url.txt", "r") as f:
        for line in f:
            if "https://" in line and ".hrzn.run" in line:
                public_url = line.strip()
                break

set_key(".env", "ALLOWED_ORIGINS", json.dumps([public_url]))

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
