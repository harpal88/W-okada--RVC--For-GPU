
# 🌟 Additionals :- 

apt-get update -qq
apt-get install -y portaudio19-dev libportaudio2 libportaudiocpp0 
pip install pyaudio colorama dotenv pyngrok

curl -fsSL https://deb.nodesource.com/setup_20.x | bash -
apt-get install -y nodejs

curl -fsSL https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64 -o /workspace/cloudflared
chmod +x /workspace/cloudflared


# 🚀 WOkada Voice Changer Cloud Setup (GPU-Ready for RunPod)

This repository provides **easy-to-use GPU scripts** to run the **latest fork of [WOkada Voice Changer (RVC)](https://github.com/w-okada/voice-changer)** on the **cloud (RunPod)** — perfect for users who don’t have sufficient GPU resources locally.

With these scripts, you can quickly **set up, configure, and launch** the WOkada Voice Changer environment on RunPod using either **Cloudflare / LocalTunnel / HRZN Tunnel** or **NGROK configurations**.

---

## 🌟 Features

* ✅ **Run on Cloud (RunPod)** — no local GPU required
* ⚙️ **Automated setup and execution scripts**
* 🌐 **Supports Cloudflare, LocalTunnel, and HRZN tunnels** (for easy public access)
* 💻 **NGROK configuration** for one-click full setup
* 🔄 **Uses the latest WOkada fork** of RVC

---

## 📁 Repository Structure

| File                | Description                                                                                                                             |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `setup_runpod.sh`   | Sets up the full WOkada Voice Changer environment on RunPod (installs dependencies, prepares GPU environment).                          |
| `execute_runpod.sh` | Executes or runs the WOkada Voice Changer after setup. Useful for reruns or restarting the app.                                         |
| `runpod_server.sh`  | One-step setup and run script. Performs both setup and execution automatically using **NGROK configuration** (does not support tunnels). |

---

## 🧩 How It Works

There are **two main usage patterns**:

### Option 1: Independent Setup + Execution

Use this method if you want more flexibility or wish to use **Cloudflare**, **LocalTunnel**, or **HRZN tunnel** for external access.

1. **Setup Environment**

   ```bash
   bash setup_runpod.sh
   ```
2. **Run the Voice Changer**

   ```bash
   bash execute_runpod.sh
   ```

### Option 2: All-in-One RunPod Server (NGROK Config)

If you prefer a **single-step process**, use the all-in-one script — ideal for NGROK setups.

```bash
bash runpod_server.sh
```

> ⚠️ Note: `runpod_server.sh` currently supports only **NGROK configurations** and does **not** include tunnel options.

---

## 🧠 Requirements

* RunPod account with a **GPU-enabled pod**
* Basic understanding of **RunPod templates** or container setups
* (Optional) **Cloudflare Tunnel / LocalTunnel / HRZN Tunnel** credentials for public access

---

## 💡 Tips

* If you want to access the Voice Changer UI publicly, use the **setup + execute** method (Option 1).
* If you just want it running fast and locally in the pod, use **runpod_server.sh** (Option 2).
* Always ensure your RunPod has **CUDA / GPU drivers** properly enabled.

---

## 🛠️ Troubleshooting

* If you face issues with tunnels not connecting, check your environment variables or tunnel tokens.
* Ensure that all required dependencies (Python, CUDA, etc.) are installed via the setup script.
* Restart the pod if GPU initialization fails on the first attempt.

---

## 📜 License

This project is distributed under the **MIT License**.
Please respect the licenses of **WOkada Voice Changer** and related RVC components.

---

## 🙌 Acknowledgements

* [WOkada Voice Changer (RVC)](https://github.com/w-okada/voice-changer)
* [RunPod Cloud GPU Platform](https://www.runpod.io/)
* Community contributors who support open GPU voice conversion setups.

---

Would you like me to make this more **technical (with command flags, env variables, and RunPod setup steps)** or keep it in this **user-friendly style**?
