# 🌸 Iris Flower Classifier — Setup Guide

> **No technical knowledge required.** Follow each step in order and your tool will be running in under 5 minutes.

---

## ✅ Requirements

Before you start, make sure you have the following. **You only need to do this once.**

| What you need | How to get it |
|---|---|
| 🐳 **Docker Desktop** | Download free at [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/) — install it like any normal program |
| 💻 **Terminal (Command Prompt)** | Already on your computer — no install needed (see below how to open it) |
| 📦 **The project folder** | The file `iris-classifier-docker.zip` was sent to you — double-click it to unzip, you will get a folder called **iris-docker** |
| 🌐 **Internet connection** | Only needed during Step 2 (the first build). After that the tool works offline |

### How to open the Terminal

- **Windows:** Press the `Windows` key → type `cmd` → press `Enter`
- **Mac:** Press `Cmd + Space` → type `Terminal` → press `Enter`

> ⚠️ **Important:** Make sure Docker Desktop is open and running before continuing. You should see a whale 🐳 icon in your taskbar (Windows) or menu bar (Mac).

---

## 🚀 Setup Steps

### Step 1 — Go to the project folder

In the terminal, type `cd` followed by the path to your **iris-docker** folder.

**Windows example (if you unzipped to the Desktop):**
```
cd C:\Users\YourName\Desktop\iris-docker
```

**Mac example:**
```
cd ~/Desktop/iris-docker
```

> 💡 **Tip:** Not sure of the path? Open your file explorer, find the **iris-docker** folder, then drag and drop it straight into the terminal window — the path fills in automatically. Then press `Enter`.

---

### Step 2 — Build the container *(one-time only)*

Copy and paste this command exactly, then press `Enter`:

```
docker build -t iris-classifier:latest .
```

> ⏳ This takes **1 to 3 minutes** on the first run. You will see text scrolling — that is completely normal. Wait until you see **"Successfully built"** before moving on. Do not close the terminal.

---

### Step 3 — Start the classifier

Copy and paste this command, then press `Enter`:

```
docker-compose up -d
```

> ✅ When you see **"Started"** or **"Running"**, the tool is live and ready to use.
>
> **Steps 1–3 only need to be done once.** Next time, you only need Steps 1 and 3.

---

### Step 4 — Open the tool in your browser

Open any web browser (Chrome, Edge, Safari, Firefox) and go to this address:

```
http://localhost:8000/docs
```

You will see a page titled **"Iris Classifier API"**. This is your tool.

#### How to make a prediction

1. Click the green bar that says **POST /predict**
2. Click the **"Try it out"** button on the right
3. Enter the flower measurements in the boxes (in centimetres):
   - `sepal_length` — length of the sepal
   - `sepal_width` — width of the sepal
   - `petal_length` — length of the petal
   - `petal_width` — width of the petal
4. Click **"Execute"**
5. The result appears below — showing the flower species and the model's confidence

> 💡 **Example to try:** sepal_length: `5.1` · sepal_width: `3.5` · petal_length: `1.4` · petal_width: `0.2`
> Expected result → **Setosa** 🌸

---

## 🌺 The 3 Flower Species

The tool can identify these three types of Iris flowers:

| Species | Description |
|---|---|
| 🌸 **Setosa** | Smallest petals — the easiest to identify |
| 🌺 **Versicolor** | Medium size — intermediate features |
| 🌷 **Virginica** | Largest petals — the most robust species |

---

## 🛑 When You Are Done

To **stop** the tool, run:

```
docker-compose down
```

To **start it again** next time (from the iris-docker folder):

```
docker-compose up -d
```

Then go back to `http://localhost:8000/docs` in your browser.

---

## ❌ Troubleshooting

**"docker: command not found"**
Docker Desktop is not installed or not running. Make sure you installed it and the whale icon is visible in your taskbar or menu bar.

---

**Browser shows "This site can't be reached"**
The container is not running. Go back to Step 3 and run `docker-compose up -d` again.

---

**The build fails with an error**
Make sure you are connected to the internet and that you ran the `cd` command first so the terminal is inside the **iris-docker** folder.

---

## 📞 Need Help?

If anything goes wrong, copy the error message from the terminal and send it to us — we will sort it out for you.

📧 **support@yourcompany.com**

---

*Iris Flower Classifier · Powered by Docker & scikit-learn*
