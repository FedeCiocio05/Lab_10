from database.DB_connect import DBConnect
from model.filiale import Filiale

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
        #metodo per recuperare gli archi

        cnx = DBConnect.get_connection()

        if cnx is None:
            raise ConnectionError("Impossibile connettersi al database.")

        cursor = cnx.cursor(dictionary=True)

        try:
            query = """
                        SELECT 
                    """

            cursor.execute(query, (soglia,))

            x = {}

            for riga in cursor:
                pass

            return x

        finally:
            cursor.close()
            cnx.close()
    # TODO