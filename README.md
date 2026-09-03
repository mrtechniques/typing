# Typing Trainer Suite

A desktop typing practice and training suite built in Python with **PyQt5** and **Matplotlib**, featuring real-time typing metrics, adaptive learning algorithms, and visual performance graphing.

---

## 📁 Files in this Folder

| File | Name | Description |
| :--- | :--- | :--- |
| [`typing.py`](typing.py) | **Typing Trainer v1** | Clean, minimalist desktop app showing target words, auto-clearing input on Enter, and calculating real-time WPM (Words Per Minute) and Accuracy. |
| [`typing2.py`](typing2.py) | **Adaptive Typing Trainer v2** | Advanced trainer with a virtual keyboard heatmap highlighting weak keys in red, adaptive drill generation focused on problem letters, particle animations, and a progress line chart. |

---

## 🛠️ First-Time Installation & Prerequisites

Both applications require Python 3.8+ and external GUI / plotting libraries.

### 1. Open Terminal / PowerShell
Navigate to the `Typing` directory:


### 2. Install Required Dependencies
Run the following pip command:
```powershell
pip install PyQt5 matplotlib
```

*(Note: `PyQt5` provides the desktop windowing and widgets, while `matplotlib` generates the WPM performance graph in `typing2.py`.)*

---

## 🚀 How to Run

### Running Version 1: Basic Typing Trainer (`typing.py`)
```powershell
python typing.py
```
* Type the displayed word into the input box and hit **Enter**.
* WPM and Accuracy update automatically after each submission.

### Running Version 2: Adaptive Trainer (`typing2.py`)
```powershell
python typing2.py
```
1. Click **Start Practice** on the welcome screen.
2. Type the target word in the input box and press **Enter**.
3. Watch the virtual keyboard highlight letters you struggle with.
4. Click **Show Progress Graph** at any time to open a Matplotlib graph plotting your speed progression across all attempts.

---

## 🧠 How the Code Works

### Real-Time Statistics
* **Elapsed Time**: Begun upon first keypress/submission: $t = \text{now} - \text{start\_time}$.
* **WPM (Words Per Minute)**: Calculated as:
  $$\text{WPM} = \frac{\text{Correct Words}}{\text{Elapsed Seconds}} \times 60$$
* **Accuracy Percentage**: Calculated as:
  $$\text{Accuracy} = \frac{\text{Correct Words}}{\text{Total Attempts}} \times 100$$

### Adaptive Drill Engine (`typing2.py`)
* **Weak Key Tracking**: When a mistyped word is entered, the app counts which characters were entered incorrectly into a `defaultdict(int)` frequency map (`self.weak`).
* **Visual Heatmap**: Any letter with more than 2 recorded mistakes turns **red** on the virtual on-screen keyboard.
* **Targeted Practice**: When selecting the next word, there is a 70% probability the engine picks a drill word starting with your most frequently mistyped letter, forcing targeted muscle memory reinforcement.
* **Particle Effects**: Correct entries trigger a 10-particle physics explosion animated via `QPainter` and a 30ms `QTimer` tick.
