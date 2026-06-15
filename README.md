# Data Structures (DS) Project

**Author:** TASTAOUTE Mohamed

## Overview

This project implements fundamental data structures in Python for educational purposes. Each data structure includes basic operations and demonstrates core concepts used in computer science and software development.

---

## Project Structure

### 1. **linked_list.py** - Singly Linked List
A linear data structure where each element (node) contains data and a pointer to the next node.

#### Node Class
```python
class node:
    def __init__(self, data, next):
        self.data = data      # Data stored in the node
        self.next = next      # Reference to the next node
```

#### Linked List Class - Main Methods

| Method | Description | Time Complexity |
|--------|-------------|-----------------|
| `add(data)` | Add element to the end of the list | O(n) |
| `push(data)` | Add element to the beginning | O(1) |
| `pop()` | Remove element from the end | O(n) |
| `shift()` | Remove element from the beginning | O(1) |
| `find_by_data(data)` | Search for an element | O(n) |
| `remove(node)` | Remove specific node | O(n) |
| `remove_by_data(data)` | Remove by data value | O(n) |
| `show()` | Display all elements | O(n) |

#### Usage Example
```python
from linked_list import linked_list

ll = linked_list()
ll.add(10)
ll.add(20)
ll.add(30)
ll.push(5)      # List: 5 -> 10 -> 20 -> 30
ll.show()
data = ll.shift()  # Removes 5
```

---

### 2. **doubly_linked_list.py** - Doubly Linked List
A linear data structure where each node has pointers to both the next AND previous nodes, allowing bidirectional traversal.

#### Doubly Node Class
```python
class doubly_node(node):
    def __init__(self, data, previos, next):
        self.data = data         # Data stored in the node
        self.previos = previos   # Reference to previous node
        self.next = next         # Reference to next node
```

#### Doubly Linked List - Main Methods

| Method | Description | Time Complexity |
|--------|-------------|-----------------|
| `add(data)` | Add element to the end | O(1) |
| `push(data)` | Add element to the beginning | O(1) |
| `pop()` | Remove element from the end | O(1) |
| `shift()` | Remove element from the beginning | O(1) |
| `find_by_data(data)` | Search for an element | O(n) |
| `remove(node)` | Remove specific node | O(1) |
| `remove_by_data(data)` | Remove by data value | O(n) |
| `show()` | Display all elements | O(n) |

#### Key Advantage
**Faster removal operations** - O(1) instead of O(n) for singly linked lists, since we can access both neighbors.

#### Usage Example
```python
from doubly_linked_list import doubly_linked_list

dll = doubly_linked_list()
dll.add(10)
dll.add(20)
dll.add(30)
dll.push(5)     # List: 5 <-> 10 <-> 20 <-> 30
dll.show()
data = dll.pop()   # Removes 30
```

---

### 3. **queue.py** - Queue (FIFO)
**First-In-First-Out (FIFO)** data structure. First element added is the first element removed.

#### Queue - Main Methods

| Method | Description |
|--------|-------------|
| `enqueue(data)` | Add element to back of queue |
| `dequeue()` | Remove and return element from front |
| `remove(data)` | Remove element by value |
| `get_by_data(data)` | Get data from node with specified value |

#### Use Cases
- Print job scheduling
- Request handling in web servers
- BFS (Breadth-First Search) algorithms
- Buffer management

#### Usage Example
```python
from queue import queue

q = queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)    # Queue: 1, 2, 3
first = q.dequeue()  # Returns 1 (FIFO)
```

---

### 4. **stack.py** - Stack (LIFO)
**Last-In-First-Out (LIFO)** data structure. Last element added is the first element removed.

#### Stack - Main Methods

| Method | Description |
|--------|-------------|
| `set(data)` | Push element onto stack |
| `get()` | Pop and return element from top |
| `remove(data)` | Remove element by value |
| `get_by_data(data)` | Get node with specified data |

#### Use Cases
- Function call stack (programming languages)
- Undo/Redo functionality
- Expression evaluation (parentheses matching)
- DFS (Depth-First Search) algorithms
- Backtracking algorithms

#### Usage Example
```python
from stack import stack

s = stack()
s.set(1)
s.set(2)
s.set(3)        # Stack: 3, 2, 1
top = s.get()   # Returns 3 (LIFO)
```

---

### 5. **priority_queue.py**
*Currently empty - to be implemented*

A priority queue where elements are served based on priority rather than insertion order.

---

## Comparison Table

| Data Structure | Add | Remove | Search | Best Use Case |
|---|---|---|---|---|
| Singly Linked List | O(n) or O(1)* | O(n) | O(n) | Basic sequencing |
| Doubly Linked List | O(1) | O(1)** | O(n) | Fast insertions/deletions |
| Queue | O(1) | O(1) | O(n) | FIFO ordering |
| Stack | O(1) | O(1) | O(n) | LIFO ordering |

*O(1) at beginning, O(n) at end  
**O(1) if you have node reference

---

## Key Concepts

### 1. **Node**
- Basic building block of linked structures
- Contains data and pointer(s) to other nodes

### 2. **Traversal**
- Process of accessing each element in sequence
- Forward traversal: follow `next` pointers
- Backward traversal (doubly linked): follow `previos` pointers

### 3. **Time Complexity**
- Important for choosing the right data structure
- Different operations have different complexities

### 4. **Memory Efficiency**
- Linked lists use dynamic memory allocation
- No need to pre-allocate fixed size like arrays
- Trade-off: extra memory for pointers

---

## Installation & Usage

### Requirements
- Python 3.x

### Basic Setup
```python
# Import the data structure you need
from DS.linked_list import linked_list
from DS.doubly_linked_list import doubly_linked_list
from DS.queue import queue
from DS.stack import stack

# Create an instance
ll = linked_list()

# Use the methods
ll.add(10)
ll.add(20)
ll.show()
```

---

## Learning Path

1. **Start with:** Singly Linked List - understand basic node concept
2. **Progress to:** Doubly Linked List - bidirectional traversal
3. **Then learn:** Queue - understand FIFO principle
4. **Then learn:** Stack - understand LIFO principle
5. **Advanced:** Priority Queue - weighted access patterns

---

## Common Operations

### Adding Elements
```python
ll.add(data)      # Add to end
ll.push(data)     # Add to beginning
```

### Removing Elements
```python
ll.pop()          # Remove from end
ll.shift()        # Remove from beginning
ll.remove(node)   # Remove specific node
ll.remove_by_data(data)  # Remove by value
```

### Searching
```python
node = ll.find_by_data(data)  # Find node with data
```

### Display
```python
ll.show()         # Print all elements
```

---

## Important Notes

- **started flag** - Distinguishes between an empty list and a list containing None data
- **Pointers** - Use `next` for forward navigation, `previos` for backward navigation (note: typo in spelling preserved from original code)
- **Node References** - Many operations work with node references for O(1) performance

---

## Educational Value

This project demonstrates:
✓ Object-oriented programming concepts  
✓ Pointer/reference management  
✓ Time complexity analysis  
✓ Memory management  
✓ Data structure design patterns  
✓ Algorithm implementation  

---

## Future Enhancements

- [ ] Priority Queue implementation
- [ ] Tree data structures (Binary Tree, BST)
- [ ] Graph data structures
- [ ] Hash tables
- [ ] Test suite/unit tests
- [ ] Performance benchmarking
- [ ] Visualization tools

---

**Last Updated:** 2026-06-15  
**Author:** TASTAOUTE Mohamed
