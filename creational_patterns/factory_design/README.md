## Factory Design Pattern (Creational)

### Implementation
- [`factory.py`](factory.py)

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
