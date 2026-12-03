# Compare: loops in Python, C, Java and JavaScript

*Chapter 10 · Compare. The book says in words where Python's loops differ from other languages; here is the code, each program really run.*

You do not need Java or JavaScript for the exam. The differences below are the places where a habit from one language gives a wrong answer in another. C writes its loops exactly as Java does.

## 1. The three-part for loop

C, Java and JavaScript write a counting loop with three parts in round brackets: the start, the test and the update, separated by semicolons. They are exactly the four parts of a `while` (section 10.2) packed into one line. Python's `for` takes the values of a `range()` instead.

<div class="grid" markdown>

<div markdown>
**Python**

```python
for i in range(1, 6):
    print(i)
```

```text
1
2
3
4
5
```
</div>

<div markdown>
**Java**

```java
for (int i = 1; i <= 5; i++) {
    System.out.println(i);
}
```

```text
1
2
3
4
5
```
</div>

<div markdown>
**JavaScript**

```javascript
for (let i = 1; i <= 5; i++) {
    console.log(i);
}
```

```text
1
2
3
4
5
```
</div>

</div>

## 2. i++ and i += 1

`i++` adds 1 to `i` in C, Java and JavaScript. Python has no `++`: write `i += 1` or `i = i + 1`. (In Python `i++` is a `SyntaxError`, section 8.6.)

<div class="grid" markdown>

<div markdown>
**Python**

```python
i = 5
i += 1
print(i)
```

```text
6
```
</div>

<div markdown>
**Java**

```java
int i = 5;
i++;
System.out.println(i);
```

```text
6
```
</div>

<div markdown>
**JavaScript**

```javascript
let i = 5;
i++;
console.log(i);
```

```text
6
```
</div>

</div>

## 3. The while loop

The same in all four, except for the brackets: the condition in `( )` and the body in `{ }` in the other three.

<div class="grid" markdown>

<div markdown>
**Python**

```python
n = 10
while n > 0:
    print(n)
    n = n - 4
```

```text
10
6
2
```
</div>

<div markdown>
**Java**

```java
int n = 10;
while (n > 0) {
    System.out.println(n);
    n = n - 4;
}
```

```text
10
6
2
```
</div>

<div markdown>
**JavaScript**

```javascript
let n = 10;
while (n > 0) {
    console.log(n);
    n = n - 4;
}
```

```text
10
6
2
```
</div>

</div>

## 4. do … while: the test at the end

C, Java and JavaScript have a loop that runs its body first and tests afterwards, so it always runs at least once. Python has none; it writes the same with `while True:` and a `break` at the end (section 10.7). Here the test is false from the start, yet the body runs once.

<div class="grid" markdown>

<div markdown>
**Python**

```python
n = 50
while True:
    print("n is", n)
    n = n + 1
    if not n < 10:
        break
```

```text
n is 50
```
</div>

<div markdown>
**Java**

```java
int n = 50;
do {
    System.out.println("n is " + n);
    n = n + 1;
} while (n < 10);
```

```text
n is 50
```
</div>

<div markdown>
**JavaScript**

```javascript
let n = 50;
do {
    console.log("n is " + n);
    n = n + 1;
} while (n < 10);
```

```text
n is 50
```
</div>

</div>

## 5. Changing the loop variable inside the body

In the three-part loop of the other languages, the update works on whatever the body left in `i`, so `i = i + 5` in the body really skips values. In Python the `for` gives `i` the next value of the range anyway, so the change is lost (the Common mistake of section 10.5).

<div class="grid" markdown>

<div markdown>
**Python**

```python
for i in range(10):
    print(i, end=" ")
    i = i + 5
print()
```

```text
0 1 2 3 4 5 6 7 8 9 
```
</div>

<div markdown>
**Java**

```java
for (int i = 0; i < 10; i++) {
    System.out.print(i + " ");
    i = i + 5;
}
System.out.println();
```

```text
0 6 
```
</div>

<div markdown>
**JavaScript**

```javascript
let line = "";
for (let i = 0; i < 10; i++) {
    line += i + " ";
    i = i + 5;
}
console.log(line);
```

```text
0 6 
```
</div>

</div>

## 6. The loop variable after the loop

In Python the loop variable keeps its last value after the loop. In Java and JavaScript a variable made in the `for` line exists only inside the loop: using it afterwards does not compile (Java) or stops the program (JavaScript).

<div class="grid" markdown>

<div markdown>
**Python**

```python
for i in range(3):
    pass
print(i)
```

```text
2
```
</div>

<div markdown>
**Java**

```java
for (int i = 0; i < 3; i++) {
}
System.out.println(i);
```

```text
compile error: cannot find symbol
```
</div>

<div markdown>
**JavaScript**

```javascript
for (let i = 0; i < 3; i++) {
}
console.log(i);
```

```text
run-time error: ReferenceError: i is not defined
```
</div>

</div>

## 7. The items of a string

Python's `for ch in "SALE":` is written `for (char ch : "SALE".toCharArray())` in Java and `for (const ch of "SALE")` in JavaScript: a "for-each" loop.

<div class="grid" markdown>

<div markdown>
**Python**

```python
for ch in "SALE":
    print(ch)
```

```text
S
A
L
E
```
</div>

<div markdown>
**Java**

```java
for (char ch : "SALE".toCharArray()) {
    System.out.println(ch);
}
```

```text
S
A
L
E
```
</div>

<div markdown>
**JavaScript**

```javascript
for (const ch of "SALE") {
    console.log(ch);
}
```

```text
S
A
L
E
```
</div>

</div>

## 8. break and continue

The same words with the same meaning in all four languages.

<div class="grid" markdown>

<div markdown>
**Python**

```python
for i in range(1, 8):
    if i == 3:
        continue
    if i == 6:
        break
    print(i)
```

```text
1
2
4
5
```
</div>

<div markdown>
**Java**

```java
for (int i = 1; i < 8; i++) {
    if (i == 3) continue;
    if (i == 6) break;
    System.out.println(i);
}
```

```text
1
2
4
5
```
</div>

<div markdown>
**JavaScript**

```javascript
for (let i = 1; i < 8; i++) {
    if (i == 3) continue;
    if (i == 6) break;
    console.log(i);
}
```

```text
1
2
4
5
```
</div>

</div>

## 9. i++ in Python

Written in Python, `i++` stops the program before it starts:

```python
i = 5
i++
print(i)
```

```text
SyntaxError: invalid syntax
```

---

*Every program on this page was run: Python 3.12.7, Java 21.0.13.1 (compiled with javac), and Node.js 26.13.1. C is described in words: its loops are written as in Java.*
