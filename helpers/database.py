import sqlite3
import os

class Database:
    def __init__(self, path: str = "/db.sql"):
        cwd = os.getcwd()
        self.connection = sqlite3.connect(cwd+path)
        self.cursor = self.connection.cursor()


    def initialize(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS songs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                artist TEXT
            );
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS fingerprints (
                hash TEXT NOT NULL,
                song_id INTEGER NOT NULL,
                time_offset INTEGER NOT NULL
            );
        """)
        

        self.cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_fingerprints_hash
            ON fingerprints(hash);
        """)
        
        self.connection.commit()
        
        
    def insert_song(self, title, artist):
        self.cursor.execute(
            "INSERT INTO songs (title, artist) VALUES (?, ?)",
            (title, artist)
        )
        self.connection.commit()
        return self.cursor.lastrowid
        


    def insert_fingerprint(self, song_hash, song_id, time_offset):        
        self.cursor.execute(
            "INSERT INTO fingerprints (hash, song_id, time_offset) VALUES (?, ?, ?)",
            (song_hash, song_id, time_offset)
        )
        self.connection.commit()
        return self.cursor.lastrowid
        
    def insert_many_fingerprints(self, rows):
        self.cursor.executemany(
            "INSERT INTO fingerprints (hash, song_id, time_offset) VALUES (?, ?, ?)", rows)
        self.connection.commit()    
    
    def get_all_fingerprints(self) :
        query = """
        SELECT * FROM fingerprints;
        """
        return self.cursor.execute(query).fetchall()
    
    
    def get_all_songs(self) :
        query = """
        SELECT * FROM songs;
        """
        return self.cursor.execute(query).fetchall()
    
    def get_song_by_id(self, song_id):
        query = f"""
        SELECT * from songs
        WHERE id == '{song_id}';
        """
        return self.cursor.execute(query).fetchone()
        
        
    def lookup_hash(self, hash) :
        return self.cursor.execute(f"SELECT * from fingerprints where hash == '{hash}'").fetchall()
        