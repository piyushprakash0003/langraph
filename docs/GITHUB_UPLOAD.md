# Uploading to GitHub

```bash
cd langgraph_rag_multi_agent
git init
git add .
git commit -m "LangGraph RAG multi-agent system"
```
Then create a new repository on github.com (do not upload code there),
and run this (replace with your username and repo name):

```bash
git remote add origin https://github.com/<username>/<repo>.git
git branch -M main
git push -u origin main
```
`.env` will not be uploaded — it is in `.gitignore`. If your documents
are private, remove those files from `data/` before adding them.
