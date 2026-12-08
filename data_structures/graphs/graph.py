from abc import ABC, abstractmethod
from data_structures.graphs.node import Node
from data_structures.graphs.edge import Edge

class Graph[T](ABC):
    def __init__(self):
        self._nodes: list[Node[T]] = []
        self._edges: list[Edge[T]] = []

    def add_node(self, node: Node[T]) -> bool:
        if node is None or node in self._nodes : return False

        self._nodes.append(node)
        return True

    def remove_node(self, node: Node[T]) -> bool:
        if node not in self._nodes:
            return False

        self._nodes.remove(node)

        self._edges = [
            edge for edge in self._edges
            if edge.source != node and edge.target != node
        ]

        return True

    def add_edge(self, source: Node[T], target: Node[T]) -> bool:
        if source is None or target is None or source not in self._nodes or target not in self._nodes: return False

        self._edges.append(Edge(source, target))
        return True

    def remove_edge(self, edge: Edge[T]) -> bool:
        if edge is None: return False

        self._edges.remove(edge)
        return True

    @property
    def nodes(self) -> list[Node[T]]:
        return self._nodes.copy()

    @property
    def edges(self) -> list[Edge[T]]:
        return self._edges.copy()

    @abstractmethod
    def get_neighbors(self, node: Node[T]) -> list[Node[T]]:
        pass
