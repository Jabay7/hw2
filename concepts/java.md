# Java

A statically typed, object-oriented programming language designed for portability via
the Java Virtual Machine (JVM). "Write once, run anywhere."

## Key Characteristics

- **Statically typed** — types are checked at compile time
- **Object-oriented** — everything (except primitives) is an object
- **Compiled to bytecode** — runs on the JVM, not native machine code
- **Garbage collected** — automatic memory management
- **Strongly typed** — no implicit conversions between incompatible types

## Hello World

```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}
```

## Versions & Features

| Version | Notable Feature                    |
|---------|------------------------------------|
| Java 5  | Generics, enhanced for-loop        |
| Java 8  | Lambdas, streams, Optional         |
| Java 11 | LTS; `var` keyword, new String APIs|
| Java 17 | LTS; records, sealed classes       |
| Java 21 | LTS; virtual threads (Project Loom)|

## Ecosystem

- **Build tools**: Maven, Gradle
- **Frameworks**: Spring, Jakarta EE, Quarkus
- **Testing**: JUnit, Mockito
- **JVM languages**: Kotlin, Scala, Clojure, Groovy
