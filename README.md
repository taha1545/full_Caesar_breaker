# Caesar Cipher FUll Breaker

modular Python project for encrypting, decrypting, and cracking Caesar ciphers using brute-force search combined with English detection and n-gram language modeling.

---

## 🧩 Project Structure

```
📁 caesar_cipher_project
├── caesar.py          # Encrypt and decrypt functions
├── breaker.py         # Brute-force all possible keys
├── word_ratio.py      # Detect if text looks English
├── ngram_model.py     # N-gram scoring model for ranking candidates
├── main.py            # Command-line interface for all operations
└── README.md          # Documentation
```

---

## ⚙️ Installation

1. **Clone the project**

   ```bash
   git clone https://github.com/taha1545/taha-cryptography100-lab1
   cd taha-cryptography100-lab1
   ```

2. **Install dependencies**

   ```bash
   pip install nltk
   ```

3. **Download English word corpus (optional but recommended)**

   ```bash
   python -m nltk.downloader words
   ```

This project also runs fine **without NLTK** — it includes a small built-in English word list.

---

## 🧠 How It Works

### 1. Caesar Cipher Basics

The Caesar cipher shifts each letter in the alphabet by a fixed number (`key`) from 0 to 25.

* Example: key = 3

  * A → D
  * B → E
  * Z → C

So:

```text
Plaintext:  HELLO WORLD
Ciphertext: KHOOR ZRUOG
```

### 2. Decryption

To decrypt, shift each letter back by the same key.

### 3. Brute-Force Cracking

The **breaker** module tries all 26 possible keys and evaluates each decrypted text using two scoring methods:

#### a. Word Ratio

It checks how many words appear in the English dictionary.

* Example: “MUSHROOM GRAPE JOY KITE” → high score ✅
* Example: “GOMBLIIG ALUJY DIS ECNY” → low score ❌

#### b. N-Gram Model

The model calculates how “English-like” a text is based on frequent letter combinations (e.g., `th`, `he`, `ing`).

#### c. Mixed Strategy (Recommended)

Combines both methods — filters with word ratio and ranks by n-gram score.

---

## 🚀 Usage Examples

### 🔐 Encrypt

```bash
python main.py --encrypt --key 3 --text "HELLO WORLD"
```

Output:

```
KHOOR ZRUOG
```

### 🔓 Decrypt

```bash
python main.py --decrypt --key 3 --text "KHOOR ZRUOG"
```

Output:

```
HELLO WORLD
```

### 🧩 Brute Force (find key automatically)

#### Word-ratio strategy

```bash
python main.py --break --strategy word --text "GOMBLIIG ALUJY DIS ECNY" --threshold 0.5 --top 10
```

#### N-gram strategy

```bash
python main.py --break --strategy ngram --text "GOMBLIIG ALUJY DIS ECNY" --top 10
```

#### Mixed strategy (best results)

```bash
python main.py --break --strategy mixed --text "GOMBLIIG ALUJY DIS ECNY" --top 10
```

Output example:

```
Candidates:
key=21 score=(0.75, -105.6) -> MUSHROOM GRAPE JOY KITE
```

---

## 🧪 Advanced Options

| Option        | Description                                 |
| ------------- | ------------------------------------------- |
| `--file`      | Read input text from a file                 |
| `--text`      | Input text directly in command line         |
| `--key`       | Caesar shift key (0–25)                     |
| `--threshold` | English word ratio threshold (default: 0.6) |
| `--top`       | Number of top candidates to display         |
| `--strategy`  | Choose between `word`, `ngram`, or `mixed`  |

---

## 🧬 Example Workflow

1. **Encrypt a message:**

   ```bash
   python main.py --encrypt --key 8 --text "ATTACK AT DAWN"
   ```

   → Output: `IBBISL IB LEOU`

2. **Lose the key**  → You only have `IBBISL IB LEOU`

3. **Run the breaker:**

   ```bash
   python main.py --break --strategy mixed --text "IBBISL IB LEOU"
   ```

   → Output will show the best key and decrypted plaintext automatically.

---

## 📘 Understanding the Model

* The **word_ratio** module uses a real English dictionary (via NLTK) to detect natural words.
* The **ngram_model** uses statistics of frequent character patterns in English.
* When you run the breaker, it uses both to filter and score every possible decryption.

---

## 🧰 Tips

* Lower the threshold (e.g., `--threshold 0.3`) for noisy text.
* Increase `--top` to view more possible keys.
* Use `--strategy mixed` for best overall accuracy.

---

## Mansouri Mohamed Taha