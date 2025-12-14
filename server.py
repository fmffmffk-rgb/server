import socket
import threading

def handle_client(client_socket, address):
    print(f"اتصال جديد من {address}")
    
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break
                
            print(f"من {address}: {message}")
            
            # إعادة إرسال الرسالة للعميل
            response = f"استلمت: {message}"
            client_socket.send(response.encode('utf-8'))
        except:
            break
    
    print(f"انقطع الاتصال مع {address}")
    client_socket.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('0.0.0.0', 12345))
    server.listen(5)
    print("الخادم يعمل على المنفذ 12345...")
    
    while True:
        client_socket, address = server.accept()
        client_thread = threading.Thread(target=handle_client, args=(client_socket, address))
        client_thread.start()

if __name__ == '__main__':
    start_server()