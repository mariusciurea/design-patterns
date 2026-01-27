# Design Patterns

## What is a Design Pattern

A **design pattern** is a reusable, proven solution to a commonly occurring problem in software design. Patterns are **not ready-made code**, but conceptual blueprints that describe how classes and objects should interact in order to solve a specific design problem.

Design patterns aim to:

* Improve code **readability** and **maintainability**
* Reduce **coupling** between components
* Promote **SOLID principles**
* Provide a shared **vocabulary** for developers

---

## Classification of Design Patterns

The classic *Gang of Four (GoF)* design patterns are grouped into three major categories based on their intent.

---

## 1. Creational Design Patterns

**Purpose:**
Handle object creation mechanisms, trying to create objects in a manner suitable to the situation while hiding the creation logic.

**Patterns in this group:**

* [Factory Design Pattern](creational_patterns/factory_design/README.md) ✅ *(implemented)*
* Abstract Factory
* Builder
* Prototype
* Singleton

Creational patterns focus on:

* Decoupling object creation from usage
* Controlling how and when objects are instantiated

---

## 2. Structural Design Patterns

**Purpose:**
Deal with object composition and structure, ensuring that different parts of a system work together efficiently.

**Patterns in this group:**

* Adapter
* Bridge
* Composite
* [Decorator](structural_patterns/Decorator/README.md)  ✅ *(to be clarify)*
* Facade
* Flyweight
* Proxy

Structural patterns focus on:

* Relationships between classes and objects
* Simplifying complex structures

---

## 3. Behavioral Design Patterns

**Purpose:**
Define how objects communicate and collaborate, distributing responsibilities among them.

**Patterns in this group:**

* [Strategy Design Pattern](behavioral_patterns/strategy_design/README.md) ✅ *(implemented)*
* Observer
* Command
* Chain of Responsibility
* State
* Template Method
* Mediator
* Iterator
* Visitor
* Memento
* Interpreter

Behavioral patterns focus on:

* Object interaction
* Separation of responsibilities

---

# Contribution Guide – Adding New Design Patterns

### Documentation Requirement

Each new design pattern must:
- Include a `README.md` in its folder
- Contain links to the exact Python file(s) implementing the pattern
- Use relative paths for all links

---

When a new design pattern is added to this project, **contributors must document it using the exact structure below**.

## Pattern Name

*(Example: Observer Design Pattern)*

### Category

Creational / Structural / Behavioral

### Intent

Short description of what the pattern is designed to achieve.

### Problem It Solves

Explain the design issue that motivates the use of this pattern.

### Solution

Describe how the pattern addresses the problem conceptually.

### Key Participants

List and describe the main roles involved in the pattern.

### When to Use

Clear scenarios where the pattern is appropriate.

### Benefits

Advantages introduced by using the pattern.

### Trade-offs

(Optional but recommended) Limitations or drawbacks.

---

**Consistency in documentation and design intent is mandatory for all contributions.**
