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

* Factory Method ✅ *(implemented)*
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
* Decorator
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

* Strategy ✅ *(implemented)*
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

# Implemented Patterns

The following design patterns are already implemented in this project and serve as **reference implementations**.

---

## Factory Design Pattern (Creational)

### Intent

Define an interface for creating objects, but let subclasses or a factory method decide which class to instantiate at runtime.

### Problem It Solves

Direct instantiation (`if/elif` or `switch` logic) tightly couples the client code to concrete classes. Adding new types requires modifying existing logic, violating the **Open/Closed Principle**.

### Solution

Move object creation logic into a dedicated **factory**, responsible only for deciding *which* object to create.

### Key Participants

* **Product (interface / abstract class)** – `FileHandler`
* **Concrete Products** – `TextFile`, `CSVFile`
* **Factory** – `FileChooser`
* **Client** – Uses the factory instead of instantiating objects directly

### When to Use

* Object type must be decided at runtime
* Multiple related classes share a common interface
* Creation logic should be centralized

### Benefits

* Decouples client from concrete implementations
* Improves extensibility
* Centralizes object creation

---

## Strategy Design Pattern (Behavioral)

### Intent

Define a family of algorithms, encapsulate each one, and make them interchangeable at runtime.

### Problem It Solves

Large conditional blocks (`if/elif`) introduce rigidity. Adding new behavior requires modifying existing logic, increasing complexity and risk.

### Solution

Extract behaviors into separate **strategy classes** that share a common interface. A **context** delegates work to the selected strategy.

### Key Participants

* **Strategy Interface** – `FileStrategy`
* **Concrete Strategies** – `TextHandler`, `CSVHandler`, `ExcelHandler`
* **Context** – `FileHandlerContext`
* **Client** – Selects and injects the strategy

### When to Use

* Multiple algorithms perform similar tasks
* Behavior must change dynamically at runtime
* Conditional logic becomes complex

### Benefits

* Eliminates complex conditional statements
* Follows Open/Closed Principle
* Encourages composition over inheritance

---

# Contribution Guide – Adding New Design Patterns

When a new design pattern is added to this project, **contributors must document it using the exact structure below**.

---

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

## Folder Structure Requirement

All new design pattern implementations must be placed in the correct folder, based on their category.

The project structure is organized as follows:
```aiignore
design_patterns/
├── behavioral_patterns/
├── creational_patterns/
├── structural_patterns/
```

**Consistency in documentation and design intent is mandatory for all contributions.**
