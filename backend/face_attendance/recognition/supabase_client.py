from supabase import create_client, Client

# Replace these with your Supabase project credentials
SUPABASE_URL =  "https://superdb.myaccessio.com"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJyb2xlIjoiYW5vbiIsImlzcyI6InN1cGFiYXNlIiwiaWF0IjoxNzU1ODAxMDAwLCJleHAiOjE5MTM1Njc0MDB9.uMtajMVPuVUqv7-jj-suVlCzRyejrHM-rPjoaZSTwRs"

# Create and expose the Supabase client
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
