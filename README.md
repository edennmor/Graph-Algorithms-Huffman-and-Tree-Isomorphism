# Graph Algorithms – Huffman Coding & Tree Isomorphism (AHU)

## Overview
This project implements two advanced graph-related algorithms in Python: **Huffman Coding** for optimal prefix-based text compression and the **AHU Tree Isomorphism Algorithm** for determining structural equivalence between labeled or unlabeled trees. The implementation includes full correctness proofs, step-by-step algorithmic explanation, complexity analysis, and testing on multiple input configurations.

### Key Capabilities
- Construction of a Huffman tree using a greedy strategy and binary heap
- Encoding and decoding text using prefix-free binary codes
- Counting character frequencies, building codebooks, and validating reversible compression
- Validation of adjacency-matrix input, DFS connectivity checks, and conversion to adjacency lists
- Identification of tree centers and canonical encoding using AHU recursive subtree labeling
- Full mapping output for isomorphic trees and explicit non-isomorphic detection
- Comprehensive testing and example cases

### Technologies & Skills Demonstrated
- Python 3, heap-based priority queue, DFS, recursion
- Tree representation: adjacency matrix & adjacency list
- Computational complexity analysis (time & space)
- Formal reasoning & algorithmic proof writing
- Data structures & graph theory fundamentals

### Main Functions
| Function | Description |
|----------|-------------|
| `encode_text()` / `decode_text()` | Huffman encoding & decoding |
| `validate_tree_matrix()` | Validates adjacency matrix structure |
| `matrix_to_adjlist()` | Efficient graph representation conversion |
| `find_tree_center()` | Computes tree center(s) |
| `encode_rooted_tree()` | AHU canonical tree encoding |
| `are_isomorphic()` | Determines if two trees are structurally identical |
| `mapping_isomorphic()` | Returns node-to-node mapping between isomorphic trees |

### How to Run
```bash
python Algo_Graph_Project.py
