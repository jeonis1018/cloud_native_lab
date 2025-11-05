import socket
import threading

HOST = "0.0.0.0"
PORT = 5000
clients = []

# 브로드캐스트 함수: 송신자를 제외한 모든 클라이언트에 메시지 전달
def broadcast(message, sender_conn):
    for client in clients:
        if client != sender_conn:
            try:
                client.send(message.encode("utf-8"))
            except:
                # 전송 실패 시 클라이언트 제거
                clients.remove(client)

# 클라이언트 연결 처리 함수
def handle_client(conn, addr):
    print(f"[Connected] {addr}", flush=True)
    clients.append(conn)
    try:
        while True:
            msg = conn.recv(1024).decode("utf-8")
            if not msg:
                break
            print(f"[Received from {addr}] {msg}", flush=True)
            broadcast(msg, conn)
    except Exception as e:
        print(f"[Error with {addr}]: {e}", flush=True)
    finally:
        print(f"[Disconnected] {addr}", flush=True)
        if conn in clients:
            clients.remove(conn)
        conn.close()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f"[Server listening on {HOST}:{PORT}]", flush=True)

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    main()