# 🤖 AI Personal Assistant

My personal AI Assistant built with Python, FastAPI, n8n and Google Gemini.
It chats in Roman Urdu and English.

## ✨ Features
- Chats in Roman Urdu
- Answers with Google Gemini
- Connected with n8n Workflow
- Built with FastAPI + Python

## 🧩 n8n Workflow
Webhook -> AI Assistant (Gemini) -> Respond to Webhook

![n8n Flow](n8n-flow.PNG)

## 🚀 How to Run
```bash
py -m uvicorn main:app --port 8002