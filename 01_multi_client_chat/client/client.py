import socket
import threading

HOST = "server"  # docker-compose.yml에서 server 서비스 이름
PORT = 5000

def receive_messages(sock):
    while True:
        try:
            msg = sock.recv(1024).decode("utf-8")
            if msg:
                print(f"[Received] {msg}", flush=True)
        except:
            # 서버 연결 종료 시 루프 탈출
            print("[Disconnected from server]", flush=True)
            break

def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))
    print(f"[Connected to server at {HOST}:{PORT}]", flush=True)

    # 메시지 수신용 스레드 시작
    threading.Thread(target=receive_messages, args=(client_socket,), daemon=True).start()

    # 메시지 입력 및 전송
    try:
        while True:
            msg = input(">> ")
            if msg.lower() in ("exit", "quit"):
                print("[Exiting]", flush=True)
                break
            client_socket.send(msg.encode("utf-8"))
    except KeyboardInterrupt:
        print("\n[Exiting]", flush=True)
    finally:
        client_socket.close()

if __name__ == "__main__":
    main()