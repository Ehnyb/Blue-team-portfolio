# Vulnerable (string concatenation):
#   cur.execute("SELECT * FROM quotes WHERE email = '" + email + "'")
# Fixed (parameterized):
def get_quotes(conn, email: str):
    cur = conn.cursor()
    cur.execute("SELECT id, project, status FROM quotes WHERE email = ?", (email,))
    return cur.fetchall()
