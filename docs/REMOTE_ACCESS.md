# Remote Access — laptop se kahin se bhi access

System hamesha tumhare laptop par chalta hai. Bahar se access ke
3 tareeke hain — jo suit kare woh chuno.

## Option 1: Same Wi-Fi / LAN (sabse easy, koi account nahi)
```bash
python -m src.app serve
```
- Laptop par: http://localhost:8000
- Phone / dusre device par (same Wi-Fi):
  laptop ka local IP dekho (Windows: `ipconfig`, Mac/Linux: `ifconfig`)
  phir kholo: http://<laptop-ip>:8000
- Windows Firewall puche to Python ko Private network par Allow karo.

## Option 2: Private access kahin se bhi — Tailscale (recommended)
1. Laptop aur phone dono par Tailscale install karke same account se login karo.
2. Laptop par server chalao: `python -m src.app serve`
3. Phone par kholo: http://<laptop-ka-tailscale-ip>:8000
   (Tailscale app mein laptop ka 100.x.x.x IP dikhega)
Ye private hai — internet par public nahi hota, sirf tumhare devices.

## Option 3: Public link — Cloudflare Tunnel / ngrok (demo ke liye)
Laptop par server chalao, phir dusri terminal mein:
```bash
# Cloudflare Tunnel (free, no signup for quick tunnel)
cloudflared tunnel --url http://localhost:8000
# YA ngrok
ngrok http 8000
```
Jo https link mile, woh kahin se bhi khulega.
Dhyaan do: ye link public hai — jiske paas link hai woh tumhare
documents se sawal puch sakta hai. Demo ke baad tunnel band kar do.

## Option 4: Hamesha online chahiye to deploy karo
Laptop band ho to local system bhi band hoga. 24x7 chahiye to:
- Is folder ke `Dockerfile` se kisi bhi cloud par deploy karo
  (Render, Railway, Fly.io, Hugging Face Spaces — jo bhi tum chuno).
- Wahan `.env` mein apna `OPENAI_API_KEY` set karo.
- Start command: `uvicorn src.api:app --host 0.0.0.0 --port 8000`
- Deploy ke baad wahan ke documents ke liye `/ingest` ek baar chalao.

## Security notes
- `.env` aur API key kabhi GitHub par mat dalo (`.gitignore` mein hai).
- Public tunnel sirf demo ke liye rakho; roz ke use ke liye Tailscale best hai.
