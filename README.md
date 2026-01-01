# 🧠 AI File System Agent

This project is an AI-powered command-line agent that can understand natural language instructions and perform file system operations safely on a local machine.

The agent uses a **step-based reasoning approach** (plan → act → observe → completed) and executes only one action at a time to ensure control, safety, and clarity.

---

## ✨ Features

- Natural language → system commands
- Step-by-step agent reasoning
- Strict schema validation using Pydantic
- Safe execution of file system operations
- Tool-based architecture (extensible)

---

## 🛠️ Available Tools

- `create_dir` – Create directories recursively  
- `write_to_file` – Write or append content to files  
- `read_file` – Read file contents  
- `list_files` – List files in a directory  
- `change_dir` – Change the current working directory  

---

## 🚀 How It Works

1. User provides a natural language command  
2. The agent plans the next step  
3. A single tool is selected and executed  
4. The observation is fed back to the agent  
5. The process repeats until the task is completed  

---

## ⚠️ Safety Note

This project intentionally restricts:
- Multiple tool calls in a single step
- Skipping execution stages
- Arbitrary or destructive commands

Always review tools before extending functionality.

---

## 📌 Example

**User Input**
