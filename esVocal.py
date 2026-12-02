es_vocal = lambda c: True if c.lower() in ("a", "e", "i", "o","u") \
                            or c.lower() in ("á", "é", "í", "ó", "ú") \
                            else False

es_vocal("a")