# Anaconda, Miniconda and pip – what is the difference?

This document is intended for students and explains the differences between **Anaconda**, **Miniconda** and **pip** in the Python ecosystem.

---

## 1. pip

- **pip** is Python's standard package manager.  
- It is used to download and install libraries from PyPI (the Python Package Index).  
- It works with simple commands:

```bash
pip install numpy
pip install requests
```

### Advantages:
- It comes with Python itself.  
- It is lightweight and simple.  
- Every package on PyPI is available.

### Disadvantages:
- Conflicts between packages are possible.  
- Managing dependencies is not always simple.

---

## 2. Anaconda

- **Anaconda** is a large distribution that includes Python, R and thousands of scientific/analytical libraries.  
- It comes with its own package manager, **conda**.  
- It is often used in data science, through Jupyter Notebook, NumPy, pandas, scikit-learn and other libraries.

### Installation:
[https://www.anaconda.com/download](https://www.anaconda.com/download)

### Advantages:
- Everything in one package (all-in-one).  
- Simplifies setting up a data science environment.  
- Has visual tools (Anaconda Navigator).

### Disadvantages:
- Very heavy (2–3 GB).  
- Comes with many extra packages that are sometimes not needed.

---

## 3. Miniconda

- **Miniconda** is a lightweight version of Anaconda.  
- It contains only Python, conda and a few basic packages.  
- The user has to install the remaining libraries themselves.

### Installation:
[https://docs.conda.io/en/latest/miniconda.html](https://docs.conda.io/en/latest/miniconda.html)

### Advantages:
- Lightweight (only a few hundred MB).  
- The user decides which packages they need.  
- More flexible for managing environments.

### Disadvantages:
- Requires additional installation steps.  
- Not everything comes "ready to use".  

---

## 4. conda vs pip

- **pip** → works only with Python packages (PyPI).  
- **conda** → works not only with Python packages but also with libraries of other languages (e.g. R).  
- conda manages dependencies better.

**Examples:**

```bash
# with pip
pip install matplotlib

# with conda
conda install matplotlib
```

---

## 5. When to use what?

- **pip** → when you need to install one or two libraries quickly, or you have a lightweight project.  
- **Anaconda** → when you work on data science, need many libraries at once and prefer "everything in one package".  
- **Miniconda** → when you need a flexible, lightweight environment and want to control yourself which packages get installed.

---

## Conclusion

- **pip** is simple and fast, but managing dependencies is sometimes difficult.  
- **Anaconda** is a large ecosystem, ready-made for data science.  
- **Miniconda** is a flexible and lightweight alternative.  

For students it is advisable to start Python with **pip**, and for data science to use **Anaconda/Miniconda**.
