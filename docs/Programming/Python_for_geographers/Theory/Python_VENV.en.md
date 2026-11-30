# 🐍 Managing Python projects effectively with virtual environments  

## 🔹 Introduction  
When you work on Python projects, you may notice that different projects need different versions of Python or of packages.  
Installing every package globally can lead to conflicts.  

👉 This is where the **virtual environment** comes in — a tool that creates an isolated space for each project and keeps things clean and efficient.  

---

## 🔹 What is a virtual environment?  
A virtual environment is a **"sandbox"** for your Python project.  
It is a separate directory that contains:  

- a specific version of Python  
- all the packages your project needs  

📖 An analogy: just as at school you have a separate exercise book for each subject, a virtual environment keeps each project's dependencies apart.  

---

## 🔹 Why use virtual environments?  

- ✅ **Avoiding conflicts** – one project uses `requests v2.25`, and another `requests v2.28`.  
- ✅ **Clean development** – the global Python stays clean.  
- ✅ **Reproducibility** – with a `requirements.txt` file, someone else can create exactly the same environment.  
- ✅ **Experiments** – try out new packages safely.  
- ✅ **Portability** – the project works the same way on another computer.  

---

## 🔹 How to create a virtual environment  

### 1. Creating it  
```bash
python -m venv venv
```

### 2. Activating it  
- **On Windows**  
```bash
.\venv\Scripts\activate
```
- **On macOS/Linux**  
```bash
source venv/bin/activate
```

👉 `(venv)` appears in the terminal — this means the virtual environment is active.  

### 3. Installing packages  
```bash
pip install requests
pip list
```

### 4. Deactivating it  
```bash
deactivate
```

---

## 🔹 Managing dependencies  

- **Creating the list**  
```bash
pip freeze > requirements.txt
```

- **Installing it in another environment**  
```bash
pip install -r requirements.txt
```

---

## 🔹 Best practices

- use **one virtual environment per project**  
- give the environment a standard name: `venv` or `.venv`  
- always create a **requirements.txt**  
- delete the environment when you no longer need the project  
- use Git to manage the code's versions and the environment  

---

## 🔹 Alternatives to venv  

- **virtualenv** – for older versions  
- **poetry / pipenv** – managing dependencies and the environment in one  
- **conda** – popular in data science  

---

## 🔹 Troubleshooting  

- ❌ `command not found` → make sure Python is on the PATH  
- ❌ the wrong version → use `python3 -m venv venv`  
- ❌ a package is not found → make sure the environment is activated  

---

## 🔹 Conclusion  

Virtual environments:  

- keep projects organised  
- spare us conflicts  
- make collaboration easier
