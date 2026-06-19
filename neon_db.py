import psycopg2

DATABASE_URL = "postgresql://neondb_owner:npg_piNtC7PlFIv2@ep-snowy-river-adtiaim0-pooler.c-2.us-east-1.aws.neon.tech/hospital?sslmode=require&channel_binding=require"

con = psycopg2.connect(DATABASE_URL)
cursor = con.cursor()

print("Connected!")