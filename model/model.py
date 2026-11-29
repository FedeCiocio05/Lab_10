from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph() #grafo non orientato [nx.DiGraph --> grafo orientato]
        self.dao = DAO()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()

        # recupero nodi e archi
        nodi = self.dao.get_filiali()
        collegamenti = self.dao.get_collegamenti(threshold)

        # per primi aggiungo i nodi
        self.G.add_nodes_from(nodi.values())
        # poi aggiungo gli archi
        for arco in collegamenti:
            u = nodi[arco.id_A] #nodo 1
            v = nodi[arco.id_B] #nodo 2

            self.G.add_edge(u, v, weight=arco.val_medio) # peso dell'arco = attributo val_medio dell'oggetto arco


        # TODO

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()
        # TODO

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()
        # TODO

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # Restituisco gli archi con le due filiali e i relativi attributi, incluso il peso.
        return self.G.edges(data=True)
        # TODO
