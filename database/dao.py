from database.DB_connect import DBConnect
from model.filiale import Filiale
from model.collegamento import Collegamento

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    def get_filiali(self):
        #metodo per recuperare i nodi

        cnx = DBConnect.get_connection()

        if cnx is None:
            raise ConnectionError("Impossibile connettersi al database.")

        cursor = cnx.cursor(dictionary=True)

        try:
            query = """
                        SELECT id, nome, provincia
                        FROM filiale
                    """

            cursor.execute(query)

            filiali_per_id = {}

            for riga in cursor:
                filiale = Filiale(
                    id=riga["id"],
                    nome=riga["nome"],
                    provincia=riga["provincia"]
                )
                filiali_per_id[filiale.id] = filiale

            return filiali_per_id

        finally:
            cursor.close()
            cnx.close()

    def get_collegamenti(self, soglia):
        #metodo per recuperare gli archi filtrati con soglia

        cnx = DBConnect.get_connection()

        if cnx is None:
            raise ConnectionError("Impossibile connettersi al database.")

        cursor = cnx.cursor(dictionary=True)

        try:
            query = """
                        SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS id_A,
                               GREATEST(id_filiale_origine, id_filiale_destinazione) AS id_B,
                               AVG(importo) AS val_medio
                        FROM bonifico
                        WHERE id_filiale_origine <> id_filiale_destinazione
                        GROUP BY id_A, id_B
                        HAVING AVG(importo) >= %s
                    """

            cursor.execute(query, (soglia,))

            lista_collegamenti = []

            for riga in cursor:
                collegamento = Collegamento(riga["id_A"], riga["id_B"], riga["val_medio"])
                lista_collegamenti.append(collegamento)

            return lista_collegamenti

        finally:
            cursor.close()
            cnx.close()
    # TODO