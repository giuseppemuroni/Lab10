from database import dao
from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()


        self.id_map = {}

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()
        if self._nodes is None:
            self._nodes = DAO.read_all_filiali()

            for node in self._nodes:
                self.id_map[node.id] = node

        if self._edges is None:
            self._edges = DAO.read_all_collegamenti()



        self.G.add_nodes_from(self._nodes)
        for edge in self._edges:
            if edge.media_importo >= threshold:
                self.G.add_edge(self.id_map[edge.id_filiale1], self.id_map[edge.id_filiale2], weight=edge.media_importo)








    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()
    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return self.G.edges(data=True)
