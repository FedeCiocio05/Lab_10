import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        testo = self._view.importo_medio_minimo.value

        if not testo or not testo.strip():
            self._view.show_alert("Inserisci una soglia.")
            return

        try:
            soglia = float(testo.strip())
        except ValueError:
            self._view.show_alert("Inserisci un valore numerico valido.")
            return

        ### - non necessario ma utile - ###
        # Una soglia negativa non è valida
        if soglia < 0:
            self._view.show_alert("La soglia non può essere negativa.")
            return
        ### - ###

        # costruisco il grafo usando la soglia scelta
        self._model.costruisci_grafo(soglia)

        lista = self._view.lista_visualizzazione
        lista.controls.clear()

        # mostro il numero totale di nodi e archi
        lista.controls.append(ft.Text(f"Numero di filiali: {self._model.get_num_nodes()}"))
        lista.controls.append(ft.Text(f"Numero di collegamenti: {self._model.get_num_edges()}"))

        # mostro ogni collegamento
        for filiale_a, filiale_b, dati in self._model.get_all_edges():
            lista.controls.append(ft.Text(f"{filiale_a} ↔ {filiale_b}: {dati['weight']:.2f} €"))

        # aggiorno la pagina
        self._view.update()

        # TODO
