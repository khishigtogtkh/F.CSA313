# Лаборатори 12 — Загварт суурилсан тест ба мини model checker

- **Овог нэр** — С.Хишигтогтох
- **Оюутны код** — B232270806

`java -version`

```text
openjdk version "17.0.21.1" 2026-11-17
OpenJDK Runtime Environment (build 17.0.21.1+2-1-24.04.1-Ubuntu)
OpenJDK 64-Bit Server VM (build 17.0.21.1+2-1-24.04.1-Ubuntu, mixed mode, sharing)
```

`mvn -version`

```text
Apache Maven 3.9.10 (5f519b97e944483d878815739f519b2eade0a91d)
Maven home: /mnt/c/Program Files/apache-maven-3.9.10
Java version: 17.0.21.1, vendor: Ubuntu, runtime: /usr/lib/jvm/java-17-openjdk-amd64
Default locale: en, platform encoding: UTF-8
OS name: "linux", version: "6.18.58.1-microsoft-standard-wsl2", arch: "amd64", family: "unix"
```

## A. Төлөвийн машин

```mermaid
stateDiagram-v2
    [*] --> IDLE : new GumballMachine(n) [n > 0]
    [*] --> SOLD_OUT : new GumballMachine(n) [n == 0]

    IDLE --> READY : insertCoin / зоос авна, true
    IDLE --> IDLE : ejectCoin / үл тоомсорлоно, false
    IDLE --> IDLE : turnCrank / үл тоомсорлоно, false
    IDLE --> IDLE : refill(n) [n > 0] / n ширхэг нэмнэ, true

    READY --> READY : insertCoin / илүү зоосыг буцаана, false
    READY --> IDLE : ejectCoin / зоосыг буцаана, true
    READY --> IDLE : turnCrank [gumballs > 1] / зоос авч, бохь гаргана, true
    READY --> SOLD_OUT : turnCrank [gumballs == 1] / зоос авч, сүүлийн бохийг гаргана, true
    READY --> READY : refill(n) [n > 0] / n ширхэг нэмнэ, true

    SOLD_OUT --> SOLD_OUT : insertCoin / зоосыг шууд буцаана, false
    SOLD_OUT --> SOLD_OUT : ejectCoin / үл тоомсорлоно, false
    SOLD_OUT --> SOLD_OUT : turnCrank / үл тоомсорлоно, false
    SOLD_OUT --> IDLE : refill(n) [n > 0] / n ширхэг нэмнэ, true
```
