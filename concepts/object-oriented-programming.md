# Object-Oriented Programming

A programming paradigm that organizes software design around objects — entities that
bundle state (fields/attributes) and behavior (methods).

## Four Pillars

### Encapsulation
Hiding internal state; exposing behavior through a public interface.
```java
class BankAccount {
    private double balance;  // hidden
    public void deposit(double amount) { balance += amount; }
    public double getBalance() { return balance; }
}
```

### Inheritance
A class (subclass) inherits state and behavior from another class (superclass).
```java
class Animal { void speak() { System.out.println("..."); } }
class Dog extends Animal { void speak() { System.out.println("Woof"); } }
```

### Polymorphism
The same interface behaves differently based on the underlying type.

### Abstraction
Exposing only essential details; hiding complexity behind interfaces or abstract classes.

## Key Concepts

- **Class** — blueprint for objects
- **Object / Instance** — a concrete realization of a class
- **Constructor** — special method called when creating an object
- **Interface** — contract specifying what methods a class must implement
- **Composition vs Inheritance** — prefer composition ("has-a") over deep inheritance chains

## Languages

Java, C++, C#, Python, Ruby, Swift — all support OOP.
