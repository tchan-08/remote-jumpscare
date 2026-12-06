import socket
import sys
import subprocess
import time
import os

arguments = {
    "--help": 2,
    "--initialise_server": 2,
    "--set_ip": 3,
    "--set_port": 3,
    "--disconnect_server": 2,
    "--load_image": 3,
    "--jumpscare": 2
}

valid_extensions = ["jpg", "jpeg", "png"]

class Server:
    def __init__(self):
        self.server: socket.socket | None = None
        self.ip: str | None = None
        self.port: int | None = None
        self.image: str | None = None
        self.jumpscaring: bool = False
        self.clients: dict[socket.socket, tuple] = {}

    def initialise_socket(self) -> None:
        if not (self.ip or self.port):
            print("ERROR: IP/Port not initialised.")
            return
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.bind((self.ip, self.port))
        print(f"Socket {self.ip} initialised on port {self.port}.")

    def refresh_clients(self, server: socket.socket, max_clients: int, listen_duration: float) -> None:
        start = time.time()
        end = time.time() + listen_duration
        clients_count = 0
        if not self.server:
            print("ERROR: Server not initialised.")
            return
        server.listen(max_clients)
        while start + time.time() < end:
            client, addr = server.accept()
            self.clients[client] = addr
            print(f"Client joined from $addr[0]$ on port $addr[1]$")
            clients_count += 1
        print(f"Clients connected: {clients_count}")

    def help(self) -> None:
        print("""
        commands:
        --help: Provides list of commands.
        --initialise_server: Initialises server (socket) if IP and port are valid.
        --set-ip [IP_ADDRESS]: Sets the server's IP if valid.
        --set-port [PORT_NUMBER]: Sets the server's port number if valid.
        --connect: Begins connection if setup correct.
        --disconnect_server: Exits connection.
        --load_image [IMAGE_PATH]: Loads image path for jumpscare if valid.
        --jumpscare: Initiates jumpscare if image loaded.
        """)

    def set_ip(self, ip: str) -> None:
        if not self._validate_ip(ip):
            print(f"ERROR: Invalid IPv4 address '{ip}'")
            return
        self.ip = ip
        print(f"IP {ip} set successfully")

    def set_port(self, port: int) -> None:
        if not self._validate_port(port):
            print(f"ERROR: Invalid port: {port}")
            return
        self.port = port
        print(f"Port {port} set successfully")

    def disconnect_server(self) -> None:
        if not self.server:
            print("ERROR: No server to disconnect from.")
            return
        self.server.shutdown(socket.SHUT_RDWR)
        self.server.close()
        self.server = None
        print("Server disconnected successfully.")

    def load_image(self, path: str) -> None:
        if not self._validate_file(path):
            print(f"ERROR: Invalid path '{path}'")
            return
        self.image = path
        print(f"Image '{path}' loaded successfully")

    def jumpscare(self) -> None:
        self.jumpscaring = True
        
    def _validate_ip(self, ip: str) -> bool:
        values = ip.split(".")
        if len(values) != 4:
            return False
        for value in values:
            if int(value) > 255 or int(value) < 0:
                return False
        param = '-n' if sys.platform == "win32" else '-c'
        result = subprocess.run(["ping", param, "1", ip], stdout=subprocess.DEVNULL)
        if result.returncode != 0:
            return False
        return True
        
    def _validate_port(self, port: int) -> bool:
        if port > 65535 or port < 1024:
            return False
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s: #check if the port number is free for use
            try:
                s.bind(("localhost", port))
                return True
            except:
                return False

    def _validate_file(self, file_path: str) -> bool:
        possible_extensions = file_path.split(".")
        if possible_extensions[-1].lower() not in valid_extensions:
            return False
        try:
            with open(file_path, "rb") as _:
                return True
        except:
            return False

    def _send_image_file(self, server: socket.socket, file_path: str, timeout: float) -> bool:
        server.settimeout(timeout) #set a timeout for new clients to join
        if len(self.clients) <= 0:
            print("No clients connected")
            return False
        
        
        
        return True

def parse_arguments(server: Server, args: list[str]):
    match args[1]:
        case "--help":
            help()

        case "--initialise_server":
            server.initialise_socket()
            
        case "--set_ip":
            if len(args) != arguments["--set_ip"]:
                print("Invalid arguments: {--set_ip [IP_ADDRESS]}")
            else:
                server.set_ip(args[2])
                
        case "--set_port":
            if len(args) != arguments["--set_port"]:
                print("Invalid arguments: {--set_port [PORT_NUMBER]}")
            else:
                server.set_port(int(args[2]))
                
        case "--initialise_server":
            server.initialise_socket()
            
        case "--disconnect_server":
            server.disconnect_server()
            
        case "--load_image":
            if len(args) != arguments["--load_image"]:
                print("Invalid arguments: {--load_image [IMAGE_PATH]}")
            else:
                server.load_image(args[2])
                
        case "--jumpscare":
            server.jumpscare()

        case _:
            print("Invalid arguments, type help() to see available commands")
            
def main(args: list[str]):
    server = Server()
    parse_arguments(server, sys.argv)
