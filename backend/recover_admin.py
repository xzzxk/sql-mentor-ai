"""Local owner recovery; requires MySQL root credentials, not website credentials."""
import getpass, hashlib, secrets
import mysql.connector

def main():
    email=input('Administrator email: ').strip().lower()
    conn=mysql.connector.connect(host='localhost',user='root',password=getpass.getpass('MySQL root password: '),database='sql_mentor_ai')
    try:
        c=conn.cursor(dictionary=True)
        try:
            c.execute('SELECT id,role FROM users WHERE email=%s FOR UPDATE',(email,))
            u=c.fetchone()
            if not u or u['role']!='admin':
                print('Administrator not found.'); return
            p=getpass.getpass('New website password (8-128 characters): ')
            if not 8<=len(p)<=128 or p!=getpass.getpass('Repeat new password: '):
                print('Passwords do not match or length is invalid.'); return
            salt=secrets.token_hex(16)
            h=hashlib.scrypt(p.encode(),salt=bytes.fromhex(salt),n=16384,r=8,p=1).hex()
            c.execute('UPDATE users SET salt=%s,password_hash=%s WHERE id=%s',(salt,h,u['id']))
            c.execute('DELETE FROM sessions WHERE user_id=%s',(u['id'],))
            c.execute('INSERT INTO admin_audit(actor_id,action,detail) VALUES(%s,%s,%s)',(u['id'],'owner_password_reset',f'user_id={u["id"]}; local MySQL root recovery'))
            conn.commit()
            print('Password updated. Sign in again.')
        finally: c.close()
    finally: conn.close()
if __name__=='__main__':
    try: main()
    except mysql.connector.Error as e: print(f'MySQL error {e.errno}: {e.msg}')
