# Remote Access — Access the System from Anywhere

The system always runs on your laptop. There are 3 ways to access it
from outside — pick the one that suits you.

## Option 1: Same Wi-Fi / LAN (easiest, no account needed)
```bash
python -m src.app serve
```
- On the laptop: http://localhost:8000
- On your phone or another device (same Wi-Fi):
  find the laptop's local IP (Windows: `ipconfig`, Mac/Linux: `ifconfig`)
  then open: http://<laptop-ip>:8000
- If Windows Firewall asks, allow Python on the Private network.

## Option 2: Private access from anywhere — Tailscale (recommended)
1. Install Tailscale on your laptop and phone and log in with the same account.
2. Start the server on the laptop: `python -m src.app serve`
3. Open on your phone: http://<laptop-tailscale-ip>:8000
   (You can see the laptop's 100.x.x.x IP in the Tailscale app)
This is private — it is not public on the internet, only your devices.

## Option 3: Public link — Cloudflare Tunnel / ngrok (for a demo)
Start the server on the laptop, then in a second terminal run:
```bash
# Cloudflare Tunnel (free, no signup for a quick tunnel)
cloudflared tunnel --url http://localhost:8000
# OR ngrok
ngrok http 8000
```
The https link you get opens from anywhere.
Note: this link is public — anyone with the link can ask questions
from your documents. Close the tunnel after the demo.

## Option 4: Always online — deploy it
If the laptop is off, the local system is off too. For 24x7 access:
- Deploy with the `Dockerfile` in this folder to any cloud
  (Render, Railway, Fly.io, Hugging Face Spaces — whichever you choose).
- Set your `OPENAI_API_KEY` in the `.env` there.
- Start command: `uvicorn src.api:app --host 0.0.0.0 --port 8000`
- After deploying, run `/ingest` once for the documents there.

## Security notes
- Never put `.env` or an API key on GitHub (it is in `.gitignore`).
- Keep a public tunnel only for demos; Tailscale is best for daily use.
