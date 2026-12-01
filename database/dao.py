from database.DB_connect import DBConnect
from model.filiale import Filiale
from model.collegamento import Collegamento

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def read_all_filiali():
        conn = DBConnect.get_connection()
        if conn is None:
            return None
        try:
            cursor = conn.cursor(dictionary = True)
            try:
                query = """SELECT *
                           FROM filiale"""
                cursor.execute(query,)
                result = []
                for row in cursor:
                    filiale = Filiale(**row)
                    result.append(filiale)

                return result

            finally:
                cursor.close()
        finally:
            conn.close()


    @staticmethod
    def read_all_collegamenti():
        conn = DBConnect.get_connection()
        if conn is None:
            return None
        try:
            cursor = conn.cursor(dictionary = True)
            try:
                query = """SELECT LEAST(id_filiale_origine ,id_filiale_destinazione) AS id_filiale1,
                           GREATEST(id_filiale_origine ,id_filiale_destinazione) AS id_filiale2,
                           AVG(importo) AS media_importo
                           FROM bonifico
                           GROUP BY id_filiale1,id_filiale2 """
                cursor.execute(query)
                result = []
                for row in cursor:
                    collegamento = Collegamento(**row)
                    result.append(collegamento)

                return result
            finally:
                cursor.close()
        finally:
            conn.close()