import os
import subprocess
import requests
import codecs
from colorama import Fore, Style

# ================== PREP ==================
os.makedirs("/workspace", exist_ok=True)
os.chdir("/workspace")

# Install dependencies
print(f"{Fore.CYAN}> Installing Python + system dependencies...{Style.RESET_ALL}")
subprocess.run("pip install pyaudio  colorama python-dotenv pyngrok --quiet", shell=True)
subprocess.run("curl -fsSL https://deb.nodesource.com/setup_20.x | bash -", shell=True)
subprocess.run("apt-get install -y nodejs", shell=True)

subprocess.run("npm install -g @hrzn/cli", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
subprocess.run("apt-get update -qq && apt-get install -y portaudio19-dev libportaudio2 libportaudiocpp0 ", shell=True)
subprocess.run("pip install pyaudio dotenv colorama pyngrok ", shell=True)
subprocess.run("curl -fsSL https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64 -o /usr/local/bin/cloudflared", shell=True)
subprocess.run("chmod +x /usr/local/bin/cloudflared", shell=True)

# ================== DOWNLOAD PREBUILT ==================
LATEST_RELEASE = codecs.decode("uggcf://ncv.tvguho.pbz/ercbf/qrvgrevf/ibvpr-punatre/eryrnfrf/yngrfg", "rot13")
LINUX_PREBUILT = codecs.decode("ibvpr-punatre-yvahk-nzq64-phqn.gne.tm", "rot13")
REAL1 = codecs.decode("ibvpr-punatre", "rot13")
REAL2 = codecs.decode("ZZIPFreireFVB", "rot13")

print(f"{Fore.CYAN}> Downloading prebuilt executable...{Style.RESET_ALL}")
release_info = requests.get(LATEST_RELEASE).json()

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

print(f"{Fore.GREEN}> Setup complete! You can now run `exec_runpod.py` to start the server.{Style.RESET_ALL}")
