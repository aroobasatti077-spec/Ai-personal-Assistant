from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
import httpx

app = FastAPI()
N8N_WEBHOOK = "https://aroobaassistant.app.n8n.cloud/webhook/2ed3da4f-b456-46e6-b77a-95acfe1d600f"

HTML = """
<!DOCTYPE html>
<html>
<head><title>My AI Assistant</title>
<style>
*{margin:0;padding:0;box-sizing:border-box;font-family:'Segoe UI',Arial}
body{background:linear-gradient(135deg,#667eea,#764ba2);height:100vh;display:flex;justify-content:center;align-items:center}
.box{width:430px;height:640px;background:white;border-radius:25px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 20px 50px rgba(0,0,0,0.3)}
.header{background:linear-gradient(135deg,#667eea,#764ba2);color:white;padding:20px;text-align:center}
.header p{font-size:13px;opacity:0.8;margin-top:3px}
#chat{flex:1;padding:18px;overflow:auto;background:#f8f9ff;display:flex;flex-direction:column;gap:10px}
.user{align-self:flex-end;background:#667eea;color:white;padding:10px 14px;border-radius:18px 18px 4px 18px;max-width:80%;font-size:14px}
.bot{align-self:flex-start;background:white;color:#333;padding:10px 14px;border-radius:18px 18px 18px 4px;max-width:85%;font-size:14px;box-shadow:0 2px 8px rgba(0,0,0,0.08)}
.input-area{display:flex;gap:8px;padding:14px;background:white;border-top:1px solid #eee}
input{flex:1;padding:12px 15px;border-radius:25px;border:1px solid #ddd;outline:none;font-size:14px}
button{padding:12px 20px;border-radius:25px;background:linear-gradient(135deg,#667eea,#764ba2);color:white;border:none;cursor:pointer;font-weight:bold}
</style>
</head>
<body>
<div class="box">
<div class="header"><h2>🤖 My AI Assistant</h2><p>Online • Apki Personal Assistant</p></div>
<div id="chat"><div class='bot'>Hello! 👋 Main apki assistant hun. Kuch poochein?</div></div>
<div class="input-area">
<input id="msg" placeholder="Yahan likhein..." onkeypress="if(event.key==='Enter') send()" />
<button onclick="send()">➤</button>
</div>
</div>
<script>
async function send(){
  let m = document.getElementById('msg').value;
  if(!m) return;
  document.getElementById('chat').innerHTML += `<div class='user'>${m}</div>`;
  document.getElementById('msg').value='';
  let chat = document.getElementById('chat'); chat.scrollTop = chat.scrollHeight;
  let r = await fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:m})});
  let d = await r.json();
  document.getElementById('chat').innerHTML += `<div class='bot'>${d.reply}</div>`;
  chat.scrollTop = chat.scrollHeight;
}
</script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def home():
    return HTML

@app.post("/api/chat")
async def chat(req: Request):
    data = await req.json()
    msg = data.get("message", "")
    try:
        async with httpx.AsyncClient() as client:
            r = await client.post(N8N_WEBHOOK, json={"message": msg}, timeout=20)
            return {"reply": r.json().get("reply", "n8n se jawab nahi aaya")}
    except:
        return {"reply": f"Tumne kaha: {msg} - Abhi n8n connect nahi hua, isliye test jawab hai."}