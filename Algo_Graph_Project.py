import heapq
from collections import Counter

class Node:
    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char
        self.left = left
        self.right = right

    def __lt__(self, other):
        if self.freq != other.freq:
            return self.freq < other.freq
        if self.char is not None and other.char is not None:
            return self.char < other.char
        if self.char is not None:
            return True
        if other.char is not None:
            return False
        return id(self) < id(other)

def build_huffman_tree(freqs):
    ordered = sorted(freqs.items(), key=lambda x: (x[1], x[0]))  # Ascending freq
    heap = [Node(freq, char) for char, freq in ordered]
    heapq.heapify(heap)

    if len(heap) == 1:
        return heap[0]

    while len(heap) > 1:
        node1 = heapq.heappop(heap)
        node2 = heapq.heappop(heap)
        merged = Node(node1.freq + node2.freq, None, node1, node2)
        heapq.heappush(heap, merged)

    return heap[0]

def build_codebook(node, prefix, codebook):
    if node.char is not None:
        codebook[node.char] = prefix or '0'
    else:
        build_codebook(node.left, prefix + '0', codebook)
        build_codebook(node.right, prefix + '1', codebook)

def encode_text (text: str) -> tuple[str, dict[str, str]]:
    if not text:
        return "", {}

    freqs = Counter(text)
    root = build_huffman_tree(freqs)
    codebook = {}
    build_codebook(root, "", codebook)

    encoded = ''.join(codebook[c] for c in text)
    sorted_codebook = dict(sorted(codebook.items(), key=lambda x: (-freqs[x[0]], x[0])))
    return encoded, sorted_codebook

def decode_text (encoded_text: str, codes: dict[str, str]) -> str:
    if not encoded_text:
        return ""

    reverse_codes = {v: k for k, v in codes.items()}
    result = []
    buffer = ""

    for bit in encoded_text:
        buffer += bit
        if buffer in reverse_codes:
            result.append(reverse_codes[buffer])
            buffer = ""

    return ''.join(result)

def validate_tree_matrix(adj: list[list[bool]]) -> bool:
    if not adj or not all(isinstance(row, list) for row in adj):
        return False
    n = len(adj)
    if any(len(row) != n for row in adj):
        return False

    if any(not isinstance(val, bool) for row in adj for val in row):
        return False

    for i in range(n):
        if adj[i][i]:
            return False

    for i in range(n):
        for j in range(n):
            if adj[i][j] != adj[j][i]:
                return False

    edge_count = sum(adj[i][j] for i in range(n) for j in range(i+1, n))
    if edge_count != n - 1:
        return False

    visited = set()

    def dfs(node):
        visited.add(node)
        for neighbor, connected in enumerate(adj[node]):
            if connected and neighbor not in visited:
                dfs(neighbor)

    dfs(0)
    if len(visited) != n:
        return False

    return True

def matrix_to_adjlist(matrix: list[list[bool]]) -> list[list[int]]:
    n = len(matrix)
    adj = [[] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if matrix[i][j]:
                adj[i].append(j)
    return adj


def find_tree_center(adj: list[list[int]]) -> list[int]:
    n = len(adj)
    degree = [len(neigh) for neigh in adj]
    leaves = [i for i in range(n) if degree[i] <= 1]
    removed = len(leaves)

    while removed < n:
        new_leaves = []
        for leaf in leaves:
            for neighbor in adj[leaf]:
                degree[neighbor] -= 1
                if degree[neighbor] == 1:
                    new_leaves.append(neighbor)
        removed += len(new_leaves)
        leaves = new_leaves
    return leaves


def encode_rooted_tree(adj: list[list[int]], root: int, parent: int = -1) -> str:
    labels = []
    for neigh in adj[root]:
        if neigh != parent:
            labels.append(encode_rooted_tree(adj, neigh, root))
    labels.sort()
    return "(" + "".join(labels) + ")"


def are_isomorphic (tree_1: list[list[bool]], tree2: list[list[bool]]) -> bool:
    if tree_1 == [] and tree2 == []:
        return True
    if not validate_tree_matrix(tree_1) or not validate_tree_matrix(tree2):
        return False
    if len(tree_1) != len(tree2):
        return False

    adj1 = matrix_to_adjlist(tree_1)
    adj2 = matrix_to_adjlist(tree2)

    centers1 = find_tree_center(adj1)
    centers2 = find_tree_center(adj2)

    enc1 = {encode_rooted_tree(adj1, c) for c in centers1}
    enc2 = {encode_rooted_tree(adj2, c) for c in centers2}

    return not enc1.isdisjoint(enc2)

def mapping_isomorphic (tree_1: list[list[bool]], tree2: list[list[bool]]) -> list[tuple[int, int]]: 
    if tree_1 == [] and tree2 == []:
        return [()]
    if not validate_tree_matrix(tree_1) or not validate_tree_matrix(tree2):
        return []
    if len(tree_1) != len(tree2):
        return []

    adj1 = matrix_to_adjlist(tree_1)
    adj2 = matrix_to_adjlist(tree2)

    n = len(adj1)

    centers1 = find_tree_center(adj1)
    centers2 = find_tree_center(adj2)

    def try_mapping(r1, r2):
        mapping = {}
        def dfs(u1, u2, p1, p2):
            mapping[u1] = u2
            children1 = sorted([v for v in adj1[u1] if v != p1],
                               key=lambda x: encode_rooted_tree(adj1, x, u1))
            children2 = sorted([v for v in adj2[u2] if v != p2],
                               key=lambda x: encode_rooted_tree(adj2, x, u2))
            if len(children1) != len(children2):
                return False
            for c1, c2 in zip(children1, children2):
                if not dfs(c1, c2, u1, u2):
                    return False
            return True

        if dfs(r1, r2, -1, -1) and len(mapping) == n:
            return mapping
        return None

    for c1 in centers1:
        for c2 in centers2:
            if encode_rooted_tree(adj1, c1) == encode_rooted_tree(adj2, c2):
                m = try_mapping(c1, c2)
                if m:
                    return [(k, v) for k, v in sorted(m.items())]
    return []


