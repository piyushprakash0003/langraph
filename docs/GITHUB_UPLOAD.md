# GitHub par upload karna

```bash
cd langgraph_rag_multi_agent
git init
git add .
git commit -m "LangGraph RAG multi-agent system"
```
Phir github.com par nayi repository banao (code upload mat karo wahan se),
aur ye chalao (apna username aur repo naam dalo):

```bash
git remote add origin https://github.com/<username>/<repo>.git
git branch -M main
git push -u origin main
```
`.env` upload nahi hoga — woh `.gitignore` mein hai. Apni documents
agar private hain to `data/` ki woh files add karne se pehle hata do.
