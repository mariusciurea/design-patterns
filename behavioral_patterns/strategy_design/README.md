## Strategy Design Pattern (Behavioral)

### Implementation
- [`strategy.py`](strategy.py)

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
