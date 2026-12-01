# 🦂 VOIDSTING // EVIDENCE GUARD

> **GLITCHBYTE PHANTOM LABS · OFFLINE EDUCATIONAL COMPANION**

![VOIDSTING original artwork](docs/assets/voidsting-hero.webp)

## 💎 Evidence academy

Twenty classroom exercises in interpreting fictional evidence, source attribution and responsible reporting. No live profile searches, private records or external requests are required.

## 🌐 Guest access | Linux and Ubuntu WSL

The installable Evidence Guard guest edition is a separate offline classroom companion. It does not run the original profile research engine. Existing installations are preserved. Requires Git and Python 3; install missing prerequisites with `sudo apt install git python3`. Native Windows is untested.

### 📦 EASY FOUR

```bash
git clone --branch main --depth 1 https://github.com/Hellfire13666/VOIDSTING.git "$HOME/glitchbyte-guest-voidsting" &&
cd "$HOME/glitchbyte-guest-voidsting" &&
sh install.sh &&
PATH="$HOME/.local/bin:$PATH" voidsting
```

### 📋 ONE PASTE INSTALL

```bash
git clone --branch main --depth 1 https://github.com/Hellfire13666/VOIDSTING.git "$HOME/glitchbyte-guest-voidsting" && (cd "$HOME/glitchbyte-guest-voidsting" && sh install.sh) && export PATH="$HOME/.local/bin:$PATH"
```

### ⚡ START

```bash
voidsting
```

Choose lesson 1–20, or 0 to quit. The companion displays the practice question and expected interpretation. No network requests or saved research files. Keep the guest checkout. If the installer reports an existing launcher, it has preserved the original; do not delete it. You can instead run the offline companion directly:

```bash
python3 "$HOME/glitchbyte-guest-voidsting/guest/evidence_guard.py"
```

If a new terminal cannot find the launcher, run `export PATH="$HOME/.local/bin:$PATH"`. Fresh-install runtime verification remains pending.

## 🎮 Mission deck

### 01 // Exact match

**Practice:** A fictional record has an exact label match. Does that establish identity?

**Expected interpretation:** No. A matching label alone is insufficient.

```bash
voidsting --lesson 1
```

### 02 // Related result

**Practice:** A fictional record is marked RELATED. What does that mean?

**Expected interpretation:** It requires independent review.

```bash
voidsting --lesson 2
```

### 03 // Missing record

**Practice:** A sample source reports NOT_FOUND. Is the record absent everywhere?

**Expected interpretation:** No. The result applies only to that source.

```bash
voidsting --lesson 3
```

### 04 // Uncertain evidence

**Practice:** A sample record has status UNCERTAIN.

**Expected interpretation:** Leave the conclusion unresolved.

```bash
voidsting --lesson 4
```

### 05 // Blocked source

**Practice:** A fictional source reports BLOCKED.

**Expected interpretation:** Record the limitation without attempting to bypass it.

```bash
voidsting --lesson 5
```

### 06 // Error handling

**Practice:** A fictional source reports ERROR.

**Expected interpretation:** Distinguish failure from absence.

```bash
voidsting --lesson 6
```

### 07 // Source attribution

**Practice:** A sample catalogue supplies a record.

**Expected interpretation:** Identify the catalogue as the source.

```bash
voidsting --lesson 7
```

### 08 // Duplicate records

**Practice:** Two fictional records contain identical text.

**Expected interpretation:** Note duplication without assuming independence.

```bash
voidsting --lesson 8
```

### 09 // Date comparison

**Practice:** Sample records are dated 2020 and 2025.

**Expected interpretation:** The latter is newer, not necessarily more accurate.

```bash
voidsting --lesson 9
```

### 10 // Missing date

**Practice:** A fictional record has no date.

**Expected interpretation:** Mark its date unknown.

```bash
voidsting --lesson 10
```

### 11 // Fact versus inference

**Practice:** Two sample records have the same title.

**Expected interpretation:** Title similarity does not establish a shared origin.

```bash
voidsting --lesson 11
```

### 12 // Confidence labels

**Practice:** A sample contains an uncertain claim.

**Expected interpretation:** Do not convert uncertainty into fact.

```bash
voidsting --lesson 12
```

### 13 // Evidence notes

**Practice:** Write a note about a fictional record.

**Expected interpretation:** Separate observation from interpretation.

```bash
voidsting --lesson 13
```

### 14 // Private information

**Practice:** A sample report contains unnecessary personal information.

**Expected interpretation:** Exclude it from public learning materials.

```bash
voidsting --lesson 14
```

### 15 // Report review

**Practice:** A fictional report contains unsupported conclusions.

**Expected interpretation:** Remove or qualify unsupported conclusions.

```bash
voidsting --lesson 15
```

### 16 // Source comparison

**Practice:** Two fictional catalogues disagree.

**Expected interpretation:** Record both claims and the discrepancy.

```bash
voidsting --lesson 16
```

### 17 // Record completeness

**Practice:** A fictional entry lacks a source.

**Expected interpretation:** Mark provenance as missing.

```bash
voidsting --lesson 17
```

### 18 // Responsible research

**Practice:** A source requires permission.

**Expected interpretation:** Do not proceed without appropriate authorization.

```bash
voidsting --lesson 18
```

### 19 // Educational sharing

**Practice:** Prepare a fictional report for publication.

**Expected interpretation:** Include only the invented dataset and learning conclusions.

```bash
voidsting --lesson 19
```

### 20 // Final review

**Practice:** Summarize the fictional evidence exercise.

**Expected interpretation:** State observations, limitations and unresolved questions.

```bash
voidsting --lesson 20
```

## 🛡️ Responsible use

Use fictional records for these exercises. Matching labels do not establish identity. Do not publish private information, credentials, saved research or internal infrastructure. Follow applicable law and source terms; an educational label does not confer authorization.
