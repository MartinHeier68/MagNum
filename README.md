# MagNum
![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-green.svg)
![Release: v1.0.0](https://img.shields.io/github/v/release/MartinHeier68/MagNum)

**Human-readable and lexicographically sortable magnitude number format (`EE#M`)**

## Das Problem
Wenn Zahlen als reine Zeichenketten (Strings) gespeichert werden – etwa in Dateinamen, Datenbank-Keys oder Log-Dateien –, schlägt die normale alphabetische (lexikografische) Sortierung fehl und 
unterschiedliche Längen oder Formatierungen erschweren die schnelle Erkennung der tatsächlichen numerischen Größe:

* **Klassische Schreibweise (`12400` vs. `500`):** Als String gilt `"12400" < "500"`, weil `'1'` vor `'5'` sortiert.
* **Wissenschaftliche Notation (`5e02` vs. `1.24e04`):** Als String gilt `"5e02" > "1.24e04"`, weil `'5'` nach `'1'` sortiert.
* **Suffixnotation (12K vs. 500):** Als String gilt 500 > 12K
  
## Die Lösung: Magnitude Number Format (`EE#M`)
MagNum stellt den zweistelligen Exponenten (`EE`) getrennt durch `#` vor die führende signifikante Ziffer (`M` = Mantisse/Matrix):

* **Beispiel:** `04#1` (Größenordnung $10^4$, also $10.000\text{–}19.999$) > `02#5` (Größenordnung $10^2$, also $500\text{–}599$).
* Der Exponent `EE` gibt die Anzahl der Stellen nach der ersten Ziffer an (von `00` bis `99`, also bis zur Größenordnung $10^{99}$).
* Die Zahl `0` wird als `00#0` dargestellt, `1` als `00#1` usw.
* **Spannen-Regel:** Werte von `10` bis `19` werden als `01#1` dargestellt. Gedanklich ergänzt man für die Obergrenze der Spanne so viele Neunen hinter `M`, wie der Exponent angibt (z. B. `01#1` $\rightarrow$ `10` bis `19`, `02#5` $\rightarrow$ `500` bis `599`).
* **Genauigkeit:** Standardmäßig besteht `M` aus einer Ziffer (`02#5`). Bei Bedarf können auch mehrere signifikante Ziffern verwendet werden (`04#1` für `10.000` bis `19.999`), sofern die Ziffernanzahl von `M` innerhalb eines Datensatzes einheitlich bleibt (oder mit Nullen aufgefüllt wird, z. B. `02#5`).

Der Standard-Modus deckt positive Zahlen $\ge 0$ bis $10^{99}$ ab.

---

## Erweiterungen für Werte unter 1 und gemischte Datensätze

### 1. Sub-Unit Mode (Werte zwischen `0` und `1`)
Sollen ausschließlich Werte zwischen `0` und `1` dargestellt werden, kann statt `#` das Ausrufezeichen `!` verwendet werden (`EE!M`). `EE` gibt dabei die Anzahl der Nachkommastellen an:
* Beispiel: `03!1` = `0,001` und `02!5` = `0,05` (`03!1 < 02!5`).
* *Hinweis:* Da ein größerer Exponent hier einen kleineren Wert bedeutet, muss in diesem Modus **absteigend** sortiert werden.

### 2. Offset Mode (Gemischte Datensätze $< 1$ und $\ge 1$)
Ein direktes Mischen von `#` und `!` führt zu Sortierfehlern. Sollen Zahlen kleiner als `1` und größer als `1` gemeinsam aufsteigend sortiert werden, wird `50` als Nullpunkt ($10^0$, Einerstelle) verwendet:
* **Zahlen $\ge 10$:** `50 + Exponent` (z. B. `51#1` für `10–19`, `52#5` für `500–599`)
* **Einer (`1` bis `9`):** `50#1` bis `50#9`
* **Zahlen $< 1$:** `50 - Nachkommastellen` (z. B. `49#5` für `0,5`, `47#1` für `0,001`)









# MagNum
**Human-readable and lexicographically sortable magnitude number format (`EE#M`)**

## The Problem
When numbers are stored as plain strings—such as in filenames, database keys, or log entries—standard alphabetical (lexicographical) sorting fails, and differing lengths or formats make it difficult to quickly recognize the numbers’ actual numerical magnitude:

* **Standard decimal notation (`12400` vs. `500`):** As strings, `"12400" < "500"` because `'1'` sorts before `'5'`.
* **Scientific notation (`5e02` vs. `1.24e04`):** As strings, `"5e02" > "1.24e04"` because `'5'` sorts after `'1'`.
* **Suffix notation (12K vs. 500):** As strings, 500 is considered greater than 12K because `'5'` sorts after `'1'`.

## The Solution: Magnitude Number Format (`EE#M`)
MagNum places a two-digit exponent (`EE`) separated by `#` ahead of the leading significant digit (`M` = Mantissa):

* **Example:** `04#1` (order of magnitude $10^4$, i.e., $10,000\text{–}19,999$) > `02#5` (order of magnitude $10^2$, i.e., $500\text{–}599$).
* The exponent `EE` specifies the number of digits following the first digit (ranging from `00` to `99`, covering magnitudes up to $10^{99}$).
* The value `0` is represented as `00#0`, `1` as `00#1`, and so on.
* **Range Rule:** Values from `10` to `19` are written as `01#1`. To determine the upper bound of a range mentally, simply append as many `9`s after `M` as indicated by the exponent (e.g., `01#1` $\rightarrow$ `10` to `19`, `02#5` $\rightarrow$ `500` to `599`).
* **Precision:** By default, `M` consists of a single digit (`02#5`). If higher precision is needed, multiple significant digits can be used (`04#1` for `10,000` to `19,999`), provided the digit length of `M` remains consistent across the dataset (or is right-padded with zeros, e.g., `02#5`).

The standard mode covers positive values $\ge 0$ up to $10^{99}$.

---

## Extensions for Sub-Unit Values and Mixed Datasets

### 1. Sub-Unit Mode (Values between `0` and `1`)
If a dataset exclusively contains values between `0` and `1`, an exclamation mark `!` can be used instead of `#` (`EE!M`). In this mode, `EE` represents the number of decimal places:
* **Example:** `03!1` = `0.001` and `02!5` = `0.05` (`03!1 < 02!5`).
* *Note:* Because a larger exponent represents a smaller value in this mode, datasets must be sorted in **descending** order.

### 2. Offset Mode (Mixed Datasets $< 1$ and $\ge 1$)
Mixing `#` and `!` directly within the same column causes sorting conflicts. To sort values smaller than `1` and greater than or equal to `1` together in ascending order, use `50` as the zero-point ($10^0$, ones place):
* **Values $\ge 10$:** `50 + exponent` (e.g., `51#1` for `10–19`, `52#5` for `500–599`)
* **Ones (`1` to `9`):** `50#1` to `50#9`
* **Values $< 1$:** `50 - decimal places` (e.g., `49#5` for `0.5`, `47#1` for `0.001`)



## Comparison Table

| Decimal Value | Standard Mode (`EE#M`) | Sub-Unit Mode (`EE!M`) | Offset Mode (Zero = `50`) | Numeric Range `[min, max)` |
| :--- | :---: | :---: | :---: | :--- |
| `0` | `00#0` | *n/a* | `00#0` | `0` |
| `0.001` | *n/a* | `03!1` | `47#1` | `[0.001, 0.002)` |
| `0.05` | *n/a* | `02!5` | `48#5` | `[0.05, 0.06)` |
| `0.5` | *n/a* | `01!5` | `49#5` | `[0.5, 0.6)` |
| `5` | `00#5` | *n/a* | `50#5` | `[5, 6)` |
| `12` | `01#1` | *n/a* | `51#1` | `[10, 20)` |
| `500` | `02#5` | *n/a* | `52#5` | `[500, 600)` |
| `12,400` | `04#1` | *n/a* | `54#1` | `[10,000, 20,000)` |
| `999,999` | `05#9` | *n/a* | `55#9` | `[900,000, 1,000,000)` |
| `-` | `--#-` | *n/a* | `--#-` | `Null or out of range`  |



## Python Reference Implementation (`magnum.py`)

A zero-dependency Python reference implementation is included in [`magnum.py`](magnum.py). It enforces the strict 4-character `EE#M` format and requires Python 3.10 or higher.

### Basic Usage

```python
from magnum import to_magnum, from_magnum

# Standard mode (values >= 0, strict 4-character EE#M format)
print(to_magnum(500))              # Output: "02#5"
print(to_magnum(12400))            # Output: "04#1"

# Decode back to numeric range [min, max)
print(from_magnum("02#5"))         # Output: (500.0, 600.0)
print(from_magnum("04#1"))         # Output: (10000.0, 20000.0)

# Sub-unit mode (0 < x < 1)
print(to_magnum(0.001, mode="subunit"))     # Output: "03!1"
print(from_magnum("03!1", mode="subunit"))  # Output: (0.001, 0.002)

# Offset mode (mixed datasets < 1 and >= 1, zero-point = 50)
print(to_magnum(0.5, mode="offset"))        # Output: "49#5"
print(to_magnum(500, mode="offset"))        # Output: "52#5"
